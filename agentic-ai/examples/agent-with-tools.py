#!/usr/bin/env python3
"""
Agent with Tools Example
An agent that can use external tools to accomplish tasks.
"""

from typing import List, Dict, Any, Callable
import json
import subprocess
from datetime import datetime

class Tool:
    """Represents a tool the agent can use."""
    
    def __init__(self, name: str, description: str, function: Callable):
        self.name = name
        self.description = description
        self.function = function
    
    def execute(self, *args, **kwargs):
        """Execute the tool."""
        try:
            return self.function(*args, **kwargs)
        except Exception as e:
            return f"Error: {str(e)}"

class AgentWithTools:
    """An agent that can use tools."""
    
    def __init__(self, name: str = "ToolAgent"):
        self.name = name
        self.tools: Dict[str, Tool] = {}
        self.memory: List[Dict[str, Any]] = []
    
    def register_tool(self, tool: Tool):
        """Register a tool for the agent to use."""
        self.tools[tool.name] = tool
        print(f"[{self.name}] Registered tool: {tool.name}")
    
    def list_tools(self) -> List[str]:
        """List available tools."""
        return list(self.tools.keys())
    
    def use_tool(self, tool_name: str, *args, **kwargs) -> str:
        """Use a specific tool."""
        if tool_name not in self.tools:
            return f"Tool '{tool_name}' not found. Available: {self.list_tools()}"
        
        tool = self.tools[tool_name]
        print(f"[{self.name}] Using tool: {tool_name}")
        result = tool.execute(*args, **kwargs)
        print(f"[{self.name}] Tool result: {result}")
        return result
    
    def plan(self, task: str) -> List[str]:
        """
        Plan which tools to use for a task.
        In production, this would use an LLM to decide.
        """
        plan = []
        
        # Simple rule-based planning (replace with LLM)
        task_lower = task.lower()
        
        if "file" in task_lower or "read" in task_lower:
            plan.append("read_file")
        elif "write" in task_lower or "create" in task_lower:
            plan.append("write_file")
        elif "calculate" in task_lower or "math" in task_lower:
            plan.append("calculator")
        elif "time" in task_lower or "date" in task_lower:
            plan.append("get_time")
        elif "search" in task_lower:
            plan.append("web_search")
        else:
            plan.append("general_assistant")
        
        return plan
    
    def execute_task(self, task: str) -> str:
        """Execute a task using available tools."""
        print(f"\n{'='*50}")
        print(f"Agent: {self.name}")
        print(f"Task: {task}")
        print(f"{'='*50}\n")
        
        # Plan which tools to use
        tool_plan = self.plan(task)
        print(f"[{self.name}] Plan: Use tools {tool_plan}")
        
        # Execute tools
        results = []
        for tool_name in tool_plan:
            result = self.use_tool(tool_name, task)
            results.append(result)
        
        # Combine results
        final_result = " | ".join(str(r) for r in results)
        
        # Store in memory
        self.memory.append({
            "task": task,
            "tools_used": tool_plan,
            "result": final_result,
            "timestamp": datetime.now().isoformat()
        })
        
        return final_result

# Tool Definitions

def calculator_tool(expression: str) -> str:
    """Calculate a mathematical expression."""
    try:
        # Simple calculator (use eval carefully in production!)
        # In production, use a proper math parser
        result = eval(expression.replace("calculate", "").strip())
        return f"Result: {result}"
    except:
        return "Could not calculate"

def get_time_tool(query: str = "") -> str:
    """Get current time."""
    now = datetime.now()
    return f"Current time: {now.strftime('%Y-%m-%d %H:%M:%S')}"

def read_file_tool(filename: str) -> str:
    """Read a file."""
    try:
        with open(filename, 'r') as f:
            content = f.read()
            return f"File content (first 200 chars): {content[:200]}"
    except FileNotFoundError:
        return f"File '{filename}' not found"
    except Exception as e:
        return f"Error reading file: {str(e)}"

def write_file_tool(filename: str, content: str) -> str:
    """Write to a file."""
    try:
        with open(filename, 'w') as f:
            f.write(content)
        return f"Successfully wrote to '{filename}'"
    except Exception as e:
        return f"Error writing file: {str(e)}"

def web_search_tool(query: str) -> str:
    """Search the web (mock implementation)."""
    # In production, use actual search API
    return f"Search results for: {query} (mock - implement with real API)"

def general_assistant_tool(task: str) -> str:
    """General assistant response."""
    return f"I can help with: {task}. Please be more specific."

def main():
    """Example usage of agent with tools."""
    
    # Create agent
    agent = AgentWithTools(name="ToolBot")
    
    # Register tools
    agent.register_tool(Tool("calculator", "Performs calculations", calculator_tool))
    agent.register_tool(Tool("get_time", "Gets current time", get_time_tool))
    agent.register_tool(Tool("read_file", "Reads a file", read_file_tool))
    agent.register_tool(Tool("write_file", "Writes to a file", write_file_tool))
    agent.register_tool(Tool("web_search", "Searches the web", web_search_tool))
    agent.register_tool(Tool("general_assistant", "General help", general_assistant_tool))
    
    # Execute tasks
    tasks = [
        "What time is it?",
        "Calculate 15 * 7 + 3",
        "Read the file README.md"
    ]
    
    for task in tasks:
        result = agent.execute_task(task)
        print(f"\nFinal result: {result}\n")
        print("-" * 50)

if __name__ == "__main__":
    main()
