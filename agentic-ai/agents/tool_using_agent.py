#!/usr/bin/env python3
"""
Tool-Using AI Agent
An agent that can use external tools to accomplish tasks
"""

from typing import Dict, List, Any, Callable
from datetime import datetime
import json

class Tool:
    """Represents a tool the agent can use"""
    
    def __init__(self, name: str, description: str, func: Callable):
        """Initialize tool"""
        self.name = name
        self.description = description
        self.func = func
    
    def execute(self, **kwargs) -> Any:
        """Execute the tool"""
        return self.func(**kwargs)

class ToolUsingAgent:
    """An AI agent that can use tools"""
    
    def __init__(self, name: str):
        """Initialize agent"""
        self.name = name
        self.tools: Dict[str, Tool] = {}
        self.memory = []
        
    def register_tool(self, tool: Tool):
        """Register a tool for the agent to use"""
        self.tools[tool.name] = tool
        print(f"[{self.name}] Registered tool: {tool.name}")
    
    def list_tools(self) -> List[Dict[str, str]]:
        """List all available tools"""
        return [
            {'name': name, 'description': tool.description}
            for name, tool in self.tools.items()
        ]
    
    def select_tool(self, task: str) -> str:
        """Select appropriate tool for a task"""
        task_lower = task.lower()
        
        # Simple tool selection logic
        if 'calculate' in task_lower or 'math' in task_lower:
            return 'calculator'
        elif 'search' in task_lower or 'find' in task_lower:
            return 'search'
        elif 'time' in task_lower or 'date' in task_lower:
            return 'time'
        else:
            return None
    
    def use_tool(self, tool_name: str, **kwargs) -> Dict[str, Any]:
        """Use a specific tool"""
        if tool_name not in self.tools:
            return {
                'error': f"Tool '{tool_name}' not found",
                'available_tools': list(self.tools.keys())
            }
        
        tool = self.tools[tool_name]
        
        try:
            result = tool.execute(**kwargs)
            return {
                'tool': tool_name,
                'result': result,
                'status': 'success',
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            return {
                'tool': tool_name,
                'error': str(e),
                'status': 'error',
                'timestamp': datetime.now().isoformat()
            }
    
    def execute_task(self, task: str) -> Dict[str, Any]:
        """Execute a task using appropriate tools"""
        print(f"\n[{self.name}] Task: {task}")
        
        # Select tool
        tool_name = self.select_tool(task)
        
        if not tool_name:
            return {
                'error': 'No suitable tool found',
                'available_tools': self.list_tools()
            }
        
        print(f"[{self.name}] Using tool: {tool_name}")
        
        # Extract parameters from task (simplified)
        # In a real system, you'd use NLP to extract parameters
        if tool_name == 'calculator':
            # Simple extraction: look for numbers
            import re
            numbers = re.findall(r'\d+', task)
            if len(numbers) >= 2:
                a, b = int(numbers[0]), int(numbers[1])
                if '+' in task:
                    result = self.use_tool('calculator', operation='add', a=a, b=b)
                elif '-' in task:
                    result = self.use_tool('calculator', operation='subtract', a=a, b=b)
                elif '*' in task or '×' in task:
                    result = self.use_tool('calculator', operation='multiply', a=a, b=b)
                elif '/' in task or '÷' in task:
                    result = self.use_tool('calculator', operation='divide', a=a, b=b)
                else:
                    result = {'error': 'Unknown operation'}
            else:
                result = {'error': 'Not enough numbers found'}
        elif tool_name == 'time':
            result = self.use_tool('time')
        elif tool_name == 'search':
            query = task.replace('search', '').replace('find', '').strip()
            result = self.use_tool('search', query=query)
        else:
            result = {'error': 'Tool execution not implemented'}
        
        # Store in memory
        self.memory.append({
            'task': task,
            'tool_used': tool_name,
            'result': result,
            'timestamp': datetime.now().isoformat()
        })
        
        return result

# Tool implementations
def calculator_tool(operation: str, a: float, b: float) -> float:
    """Calculator tool"""
    operations = {
        'add': lambda x, y: x + y,
        'subtract': lambda x, y: x - y,
        'multiply': lambda x, y: x * y,
        'divide': lambda x, y: x / y if y != 0 else None
    }
    
    if operation not in operations:
        raise ValueError(f"Unknown operation: {operation}")
    
    result = operations[operation](a, b)
    if result is None:
        raise ValueError("Division by zero")
    
    return result

def time_tool() -> str:
    """Get current time"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def search_tool(query: str) -> str:
    """Search tool (simulated)"""
    # In a real system, this would call a search API
    return f"Search results for '{query}': [Simulated results]"

def main():
    """Example usage of tool-using agent"""
    print("=" * 60)
    print("Tool-Using AI Agent Example")
    print("=" * 60)
    
    # Create agent
    agent = ToolUsingAgent(name="ToolBot")
    
    # Register tools
    agent.register_tool(Tool(
        name="calculator",
        description="Perform mathematical calculations",
        func=calculator_tool
    ))
    
    agent.register_tool(Tool(
        name="time",
        description="Get current date and time",
        func=time_tool
    ))
    
    agent.register_tool(Tool(
        name="search",
        description="Search for information",
        func=search_tool
    ))
    
    # List available tools
    print("\nAvailable tools:")
    for tool in agent.list_tools():
        print(f"  - {tool['name']}: {tool['description']}")
    
    # Execute tasks
    tasks = [
        "Calculate 15 + 27",
        "What time is it?",
        "Search for Python tutorials",
        "Calculate 100 / 4"
    ]
    
    print("\n" + "=" * 60)
    print("Executing Tasks")
    print("=" * 60)
    
    for task in tasks:
        result = agent.execute_task(task)
        print(f"\nTask: {task}")
        print(f"Result: {json.dumps(result, indent=2)}")

if __name__ == "__main__":
    main()
