#!/usr/bin/env python3
"""
Simple Agent Example
A basic agent that can answer questions and perform simple tasks.
"""

import os
from typing import List, Dict, Any

# Example using OpenAI (install: pip install openai)
# Replace with your preferred LLM provider

class SimpleAgent:
    """A simple agent that processes tasks."""
    
    def __init__(self, name: str = "Assistant"):
        self.name = name
        self.memory: List[Dict[str, Any]] = []
    
    def think(self, task: str) -> str:
        """
        Agent thinks about the task and plans what to do.
        In a real implementation, this would use an LLM.
        """
        print(f"[{self.name}] Thinking about: {task}")
        
        # Simple rule-based thinking (replace with LLM in production)
        if "calculate" in task.lower():
            return "I need to perform a calculation"
        elif "search" in task.lower():
            return "I need to search for information"
        elif "write" in task.lower():
            return "I need to write something"
        else:
            return "I need to understand what you want"
    
    def act(self, task: str, plan: str) -> str:
        """
        Agent takes action based on the plan.
        """
        print(f"[{self.name}] Acting on plan: {plan}")
        
        # Simple actions (replace with actual tool calls)
        if "calculation" in plan.lower():
            # Example: Extract numbers and calculate
            try:
                # This is simplified - real agent would parse better
                if "+" in task:
                    parts = task.split("+")
                    result = sum(int(p.strip()) for p in parts if p.strip().isdigit())
                    return f"Result: {result}"
            except:
                pass
            return "I calculated something"
        
        elif "search" in plan.lower():
            return "I searched and found relevant information"
        
        elif "write" in plan.lower():
            return "I wrote the requested content"
        
        return "I completed the task"
    
    def observe(self, result: str) -> bool:
        """
        Agent observes the result and decides if task is complete.
        """
        print(f"[{self.name}] Observing result: {result}")
        
        # Simple observation (real agent would analyze more)
        if "error" in result.lower() or "failed" in result.lower():
            return False  # Task not complete, need to retry
        return True  # Task complete
    
    def run(self, task: str) -> str:
        """
        Main agent loop: Think -> Act -> Observe
        """
        print(f"\n{'='*50}")
        print(f"Agent: {self.name}")
        print(f"Task: {task}")
        print(f"{'='*50}\n")
        
        # Step 1: Think
        plan = self.think(task)
        
        # Step 2: Act
        result = self.act(task, plan)
        
        # Step 3: Observe
        complete = self.observe(result)
        
        # Store in memory
        self.memory.append({
            "task": task,
            "plan": plan,
            "result": result,
            "complete": complete
        })
        
        if complete:
            print(f"\n[{self.name}] ✅ Task completed successfully!")
        else:
            print(f"\n[{self.name}] ⚠️  Task may need retry")
        
        return result

def main():
    """Example usage of the simple agent."""
    
    # Create an agent
    agent = SimpleAgent(name="HelperBot")
    
    # Give it tasks
    tasks = [
        "Calculate 5 + 3",
        "Search for information about Python",
        "Write a summary"
    ]
    
    for task in tasks:
        result = agent.run(task)
        print(f"\nFinal result: {result}\n")
        print("-" * 50)

if __name__ == "__main__":
    main()
