"""
DevOps Agent
An AI agent for DevOps tasks with safety controls.
"""

import json
import os
import re
import shutil
import subprocess
from datetime import datetime
from typing import Dict, Any, Optional


# =============================================================================
# DevOps Tools
# =============================================================================

def get_disk_usage() -> str:
    """Get disk usage for all mounted filesystems."""
    try:
        result = subprocess.run(
            ["df", "-h", "--output=target,pcent,size,used,avail"],
            capture_output=True, text=True, timeout=5
        )
        return result.stdout
    except Exception as e:
        return f"Error: {str(e)}"


def get_memory_usage() -> str:
    """Get memory usage information."""
    try:
        result = subprocess.run(
            ["free", "-h"],
            capture_output=True, text=True, timeout=5
        )
        return result.stdout
    except Exception as e:
        # Fallback for systems without 'free'
        try:
            import psutil
            mem = psutil.virtual_memory()
            return f"""Memory Usage:
Total: {mem.total / (1024**3):.1f} GB
Used:  {mem.used / (1024**3):.1f} GB ({mem.percent}%)
Free:  {mem.available / (1024**3):.1f} GB"""
        except ImportError:
            return "Error: Cannot determine memory usage"


def get_cpu_usage() -> str:
    """Get CPU usage information."""
    try:
        result = subprocess.run(
            ["top", "-bn1"],
            capture_output=True, text=True, timeout=10
        )
        # Extract CPU line
        for line in result.stdout.split('\n'):
            if 'Cpu' in line or 'cpu' in line:
                return f"CPU: {line}"
        return result.stdout[:500]
    except Exception as e:
        return f"Error: {str(e)}"


def get_uptime() -> str:
    """Get system uptime."""
    try:
        result = subprocess.run(
            ["uptime"],
            capture_output=True, text=True, timeout=5
        )
        return result.stdout.strip()
    except Exception as e:
        return f"Error: {str(e)}"


def list_processes(n: int = 10) -> str:
    """List top N processes by CPU/memory usage."""
    try:
        result = subprocess.run(
            ["ps", "aux", "--sort=-%mem"],
            capture_output=True, text=True, timeout=10
        )
        lines = result.stdout.strip().split('\n')
        return '\n'.join(lines[:n+1])  # +1 for header
    except Exception as e:
        return f"Error: {str(e)}"


def list_docker_containers() -> str:
    """List all Docker containers."""
    try:
        result = subprocess.run(
            ["docker", "ps", "-a", "--format", "table {{.Names}}\t{{.Status}}\t{{.Image}}"],
            capture_output=True, text=True, timeout=10
        )
        if result.returncode != 0:
            return f"Error: {result.stderr}"
        return result.stdout if result.stdout else "No containers found"
    except FileNotFoundError:
        return "Docker is not installed or not in PATH"
    except Exception as e:
        return f"Error: {str(e)}"


def get_docker_logs(container: str, lines: int = 20) -> str:
    """Get logs from a Docker container."""
    # Sanitize container name
    container = re.sub(r'[^a-zA-Z0-9_-]', '', container)
    
    try:
        result = subprocess.run(
            ["docker", "logs", "--tail", str(lines), container],
            capture_output=True, text=True, timeout=10
        )
        if result.returncode != 0:
            return f"Error: {result.stderr}"
        return result.stdout if result.stdout else result.stderr
    except FileNotFoundError:
        return "Docker is not installed"
    except Exception as e:
        return f"Error: {str(e)}"


def check_port(port: int) -> str:
    """Check if a port is in use."""
    try:
        result = subprocess.run(
            ["ss", "-tuln"],
            capture_output=True, text=True, timeout=5
        )
        lines = [l for l in result.stdout.split('\n') if str(port) in l]
        if lines:
            return f"Port {port} is in use:\n" + '\n'.join(lines)
        return f"Port {port} is not in use"
    except Exception as e:
        return f"Error: {str(e)}"


def read_log_file(filepath: str, lines: int = 50) -> str:
    """Read last N lines of a log file (safe paths only)."""
    # Safety: Only allow certain directories
    allowed_prefixes = ['/var/log/', '/tmp/']
    
    if not any(filepath.startswith(p) for p in allowed_prefixes):
        return f"Error: Access denied. Only files in {allowed_prefixes} are allowed."
    
    try:
        result = subprocess.run(
            ["tail", "-n", str(lines), filepath],
            capture_output=True, text=True, timeout=5
        )
        return result.stdout if result.stdout else "File is empty or not found"
    except Exception as e:
        return f"Error: {str(e)}"


# Tool registry
TOOLS: Dict[str, Dict[str, Any]] = {
    "disk_usage": {
        "description": "Check disk space usage. No input needed.",
        "function": lambda _: get_disk_usage()
    },
    "memory_usage": {
        "description": "Check RAM/memory usage. No input needed.",
        "function": lambda _: get_memory_usage()
    },
    "cpu_usage": {
        "description": "Check CPU usage. No input needed.",
        "function": lambda _: get_cpu_usage()
    },
    "uptime": {
        "description": "Get system uptime. No input needed.",
        "function": lambda _: get_uptime()
    },
    "processes": {
        "description": "List top processes. Input: number of processes (default 10)",
        "function": lambda n: list_processes(int(n) if n else 10)
    },
    "docker_containers": {
        "description": "List Docker containers. No input needed.",
        "function": lambda _: list_docker_containers()
    },
    "docker_logs": {
        "description": "Get Docker container logs. Input: container_name",
        "function": lambda c: get_docker_logs(c)
    },
    "check_port": {
        "description": "Check if a port is in use. Input: port number",
        "function": lambda p: check_port(int(p))
    },
    "read_log": {
        "description": "Read a log file. Input: filepath (only /var/log/* allowed)",
        "function": lambda f: read_log_file(f)
    }
}


# =============================================================================
# Agent Implementation
# =============================================================================

class DevOpsAgent:
    """DevOps-focused AI agent with safety controls."""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key
        self.history = []
        self.max_iterations = 5
        
        # Build system prompt
        tools_desc = "\n".join([
            f"- {name}: {info['description']}"
            for name, info in TOOLS.items()
        ])
        
        self.system_prompt = f"""You are a DevOps assistant with access to these tools:

{tools_desc}

When you need to use a tool, respond with JSON:
{{"tool": "tool_name", "input": "your input"}}

Guidelines:
- Check multiple metrics when diagnosing issues
- Explain findings in simple terms
- Suggest actionable solutions
- Be cautious with any changes
"""
    
    def get_response(self, messages: list) -> str:
        """Get LLM response (mock or real)."""
        if self.api_key:
            try:
                import openai
                client = openai.OpenAI(api_key=self.api_key)
                
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "system", "content": self.system_prompt}] + messages,
                    temperature=0.7
                )
                return response.choices[0].message.content
            except Exception as e:
                return f"API Error: {e}"
        else:
            return self.mock_response(messages)
    
    def mock_response(self, messages: list) -> str:
        """Mock LLM for demo without API key."""
        last = messages[-1]["content"].lower()
        
        if "tool result:" in last:
            return "Based on the results, everything looks normal."
        
        if "disk" in last or "space" in last:
            return json.dumps({"tool": "disk_usage", "input": ""})
        if "memory" in last or "ram" in last:
            return json.dumps({"tool": "memory_usage", "input": ""})
        if "cpu" in last:
            return json.dumps({"tool": "cpu_usage", "input": ""})
        if "container" in last or "docker" in last:
            return json.dumps({"tool": "docker_containers", "input": ""})
        if "process" in last:
            return json.dumps({"tool": "processes", "input": "10"})
        if "uptime" in last:
            return json.dumps({"tool": "uptime", "input": ""})
        if "port" in last:
            port = re.search(r'\d+', last)
            return json.dumps({"tool": "check_port", "input": port.group() if port else "80"})
        
        return "I can help with disk, memory, CPU, Docker, and processes. What would you like to check?"
    
    def parse_tool_call(self, response: str) -> Optional[Dict]:
        """Parse tool call from response."""
        try:
            match = re.search(r'\{[^}]+\}', response)
            if match:
                data = json.loads(match.group())
                if "tool" in data:
                    return data
        except:
            pass
        return None
    
    def run(self, user_input: str) -> str:
        """Run the agent on user input."""
        messages = [{"role": "user", "content": user_input}]
        
        print(f"\n{'='*60}")
        print(f"👤 User: {user_input}")
        print('='*60)
        
        for i in range(self.max_iterations):
            response = self.get_response(messages)
            
            tool_call = self.parse_tool_call(response)
            
            if tool_call:
                tool_name = tool_call.get("tool", "")
                tool_input = tool_call.get("input", "")
                
                print(f"\n🔧 Using: {tool_name}")
                
                if tool_name in TOOLS:
                    result = TOOLS[tool_name]["function"](tool_input)
                    print(f"📊 Result:\n{result[:500]}...")  # Truncate long results
                    
                    messages.append({"role": "assistant", "content": response})
                    messages.append({"role": "user", "content": f"Tool result:\n{result}"})
                else:
                    print(f"❌ Unknown tool: {tool_name}")
                    break
            else:
                print(f"\n🤖 Agent: {response}")
                return response
        
        return "Could not complete request."


# =============================================================================
# Main
# =============================================================================

def main():
    print("="*60)
    print("🔧 DevOps Agent")
    print("="*60)
    
    api_key = os.getenv("OPENAI_API_KEY")
    
    if api_key:
        print("Using OpenAI API")
    else:
        print("Using Mock LLM (set OPENAI_API_KEY for full features)")
    
    agent = DevOpsAgent(api_key)
    
    print("\nExample commands:")
    print("  - Check disk space")
    print("  - How much memory is being used?")
    print("  - List Docker containers")
    print("  - Show top processes")
    print("  - Is port 80 in use?")
    print("\nType 'quit' to exit\n")
    
    while True:
        try:
            user_input = input("\n👤 You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            if user_input:
                agent.run(user_input)
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
