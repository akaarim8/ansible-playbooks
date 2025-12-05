"""
Simple Tool-Using Agent
This demonstrates the core concepts of AI agents without complex dependencies.
"""

import json
import os
import re
from datetime import datetime
from typing import Dict, Any, Callable, Optional


# =============================================================================
# Tool Definitions
# =============================================================================

def calculator(expression: str) -> str:
    """
    Calculate a math expression.
    Only allows safe math operations.
    """
    # Only allow numbers and basic operators
    allowed = set("0123456789+-*/().  ")
    if not all(c in allowed for c in expression):
        return "Error: Invalid characters in expression"
    
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error: {str(e)}"


def get_current_time(format_str: str = "") -> str:
    """Get current date and time."""
    now = datetime.now()
    if format_str:
        return now.strftime(format_str)
    return now.strftime("%Y-%m-%d %H:%M:%S")


def get_day_of_week(date_str: str = "") -> str:
    """Get day of week for a date (YYYY-MM-DD) or today."""
    if date_str:
        date = datetime.strptime(date_str, "%Y-%m-%d")
    else:
        date = datetime.now()
    return date.strftime("%A")


def search_knowledge_base(query: str) -> str:
    """
    Search a simple knowledge base.
    In a real agent, this could be a vector database or search API.
    """
    knowledge = {
        "python": "Python is a high-level programming language known for its simplicity.",
        "docker": "Docker is a platform for containerizing applications.",
        "kubernetes": "Kubernetes (K8s) is a container orchestration platform.",
        "devops": "DevOps is a set of practices combining development and operations.",
        "mlops": "MLOps applies DevOps practices to machine learning.",
    }
    
    query_lower = query.lower()
    for key, value in knowledge.items():
        if key in query_lower:
            return value
    
    return f"No information found for: {query}"


# Tools registry
TOOLS: Dict[str, Dict[str, Any]] = {
    "calculator": {
        "description": "Calculate math expressions. Input: a math expression like '2 + 2' or '10 * 5'",
        "function": calculator
    },
    "get_time": {
        "description": "Get current date and time. Input: optional format string, or empty for default",
        "function": get_current_time
    },
    "get_day": {
        "description": "Get day of week. Input: date as YYYY-MM-DD, or empty for today",
        "function": get_day_of_week
    },
    "search": {
        "description": "Search knowledge base. Input: search query",
        "function": search_knowledge_base
    }
}


# =============================================================================
# Agent Implementation
# =============================================================================

def build_system_prompt() -> str:
    """Build the system prompt with available tools."""
    tools_desc = "\n".join([
        f"- {name}: {info['description']}"
        for name, info in TOOLS.items()
    ])
    
    return f"""You are a helpful AI assistant with access to these tools:

{tools_desc}

When you need to use a tool, respond with ONLY a JSON object in this exact format:
{{"tool": "tool_name", "input": "your input"}}

When you have enough information to answer the user, respond normally with the answer.

Important:
- Use tools when you need specific information
- Think step by step
- After getting a tool result, explain what you found
"""


def parse_tool_call(response: str) -> Optional[Dict[str, str]]:
    """
    Try to parse a tool call from the response.
    Returns {"tool": name, "input": input} or None.
    """
    try:
        # Look for JSON in the response
        json_match = re.search(r'\{[^}]+\}', response)
        if json_match:
            data = json.loads(json_match.group())
            if "tool" in data:
                return data
    except json.JSONDecodeError:
        pass
    
    return None


def execute_tool(tool_name: str, tool_input: str) -> str:
    """Execute a tool and return the result."""
    if tool_name not in TOOLS:
        return f"Error: Unknown tool '{tool_name}'"
    
    try:
        result = TOOLS[tool_name]["function"](tool_input)
        return result
    except Exception as e:
        return f"Error executing {tool_name}: {str(e)}"


# =============================================================================
# Mock LLM (for running without API key)
# =============================================================================

class MockLLM:
    """
    A mock LLM that simulates agent behavior.
    Used when no API key is available.
    """
    
    def __init__(self):
        self.step = 0
    
    def respond(self, messages: list) -> str:
        """Generate a mock response based on the last message."""
        last_message = messages[-1]["content"].lower()
        
        # Check if it's a tool result
        if "tool result:" in last_message:
            return "Based on the tool result, here's your answer!"
        
        # Check for math questions
        if any(word in last_message for word in ["calculate", "what is", "+", "-", "*", "/"]):
            # Extract potential math expression
            numbers = re.findall(r'\d+[\s]*[+\-*/][\s]*\d+', last_message)
            if numbers:
                return json.dumps({"tool": "calculator", "input": numbers[0]})
        
        # Check for time questions
        if any(word in last_message for word in ["time", "date", "today", "now"]):
            return json.dumps({"tool": "get_time", "input": ""})
        
        # Check for day questions
        if "day" in last_message and ("week" in last_message or "what" in last_message):
            return json.dumps({"tool": "get_day", "input": ""})
        
        # Check for search questions
        if any(word in last_message for word in ["what is", "tell me about", "explain"]):
            query = last_message.replace("what is", "").replace("tell me about", "").strip()
            return json.dumps({"tool": "search", "input": query})
        
        return "I'm a mock LLM. Try asking me to calculate something or what time it is!"


# =============================================================================
# OpenAI LLM (requires API key)
# =============================================================================

class OpenAILLM:
    """LLM using OpenAI API."""
    
    def __init__(self, api_key: str, model: str = "gpt-3.5-turbo"):
        self.api_key = api_key
        self.model = model
        self.system_prompt = build_system_prompt()
    
    def respond(self, messages: list) -> str:
        """Get response from OpenAI."""
        try:
            import openai
            
            client = openai.OpenAI(api_key=self.api_key)
            
            full_messages = [
                {"role": "system", "content": self.system_prompt}
            ] + messages
            
            response = client.chat.completions.create(
                model=self.model,
                messages=full_messages,
                temperature=0.7
            )
            
            return response.choices[0].message.content
            
        except ImportError:
            print("OpenAI package not installed. Run: pip install openai")
            return "Error: OpenAI not installed"
        except Exception as e:
            return f"Error: {str(e)}"


# =============================================================================
# Agent Class
# =============================================================================

class SimpleAgent:
    """A simple tool-using agent."""
    
    def __init__(self, llm):
        self.llm = llm
        self.max_iterations = 5  # Prevent infinite loops
    
    def run(self, user_input: str) -> str:
        """Run the agent on user input."""
        messages = [{"role": "user", "content": user_input}]
        
        print(f"\n{'='*60}")
        print(f"User: {user_input}")
        print('='*60)
        
        for i in range(self.max_iterations):
            # Get LLM response
            response = self.llm.respond(messages)
            print(f"\n🤖 Agent (step {i+1}):\n{response}")
            
            # Check for tool call
            tool_call = parse_tool_call(response)
            
            if tool_call:
                tool_name = tool_call.get("tool", "")
                tool_input = tool_call.get("input", "")
                
                print(f"\n🔧 Using tool: {tool_name}")
                print(f"   Input: {tool_input}")
                
                # Execute tool
                result = execute_tool(tool_name, tool_input)
                print(f"   Result: {result}")
                
                # Add to conversation
                messages.append({"role": "assistant", "content": response})
                messages.append({"role": "user", "content": f"Tool result: {result}"})
            else:
                # No tool call = final answer
                print(f"\n✅ Final Answer: {response}")
                return response
        
        return "I couldn't complete the task in the allowed steps."


# =============================================================================
# Main
# =============================================================================

def main():
    """Run the agent interactively."""
    print("="*60)
    print("🤖 Simple Tool-Using Agent")
    print("="*60)
    
    # Check for OpenAI API key
    api_key = os.getenv("OPENAI_API_KEY")
    
    if api_key:
        print("Using OpenAI API")
        llm = OpenAILLM(api_key)
    else:
        print("No API key found. Using Mock LLM (limited functionality)")
        print("Set OPENAI_API_KEY environment variable for full features")
        llm = MockLLM()
    
    agent = SimpleAgent(llm)
    
    print("\nAvailable tools:", list(TOOLS.keys()))
    print("\nExample queries:")
    print("  - What is 25 * 4 + 10?")
    print("  - What time is it?")
    print("  - What day of the week is it?")
    print("  - What is Python?")
    print("\nType 'quit' to exit\n")
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            if not user_input:
                continue
            
            agent.run(user_input)
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
