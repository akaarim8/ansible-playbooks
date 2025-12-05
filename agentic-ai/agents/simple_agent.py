#!/usr/bin/env python3
"""
Simple AI Agent Example
A basic agent that can perceive, reason, and act
"""

from typing import Dict, List, Any
from datetime import datetime
import json

class SimpleAgent:
    """A simple AI agent with basic capabilities"""
    
    def __init__(self, name: str, goal: str):
        """Initialize agent with name and goal"""
        self.name = name
        self.goal = goal
        self.memory = []  # Store past interactions
        self.state = "idle"  # Current state
        
    def perceive(self, observation: str) -> Dict[str, Any]:
        """Perceive the environment - receive information"""
        perception = {
            'observation': observation,
            'timestamp': datetime.now().isoformat(),
            'agent': self.name
        }
        
        # Store in memory
        self.memory.append({
            'type': 'perception',
            'data': perception
        })
        
        print(f"[{self.name}] Perceived: {observation}")
        return perception
    
    def reason(self, context: Dict[str, Any]) -> str:
        """Reason about what action to take"""
        observation = context.get('observation', '')
        
        # Simple reasoning logic
        if 'error' in observation.lower():
            action = "investigate_error"
        elif 'task' in observation.lower() or 'request' in observation.lower():
            action = "execute_task"
        elif 'question' in observation.lower():
            action = "answer_question"
        else:
            action = "wait"
        
        print(f"[{self.name}] Reasoning: Decided to {action}")
        return action
    
    def act(self, action: str, parameters: Dict[str, Any] = None) -> Dict[str, Any]:
        """Take an action"""
        if parameters is None:
            parameters = {}
        
        result = {
            'action': action,
            'agent': self.name,
            'timestamp': datetime.now().isoformat(),
            'parameters': parameters,
            'status': 'completed'
        }
        
        # Execute action based on type
        if action == "investigate_error":
            result['output'] = f"Investigating error: {parameters.get('error', 'unknown')}"
        elif action == "execute_task":
            result['output'] = f"Executing task: {parameters.get('task', 'unknown')}"
        elif action == "respond":
            result['output'] = parameters.get('response', 'No response')
        else:
            result['output'] = f"Action '{action}' executed"
        
        # Store in memory
        self.memory.append({
            'type': 'action',
            'data': result
        })
        
        self.state = action
        print(f"[{self.name}] Acting: {result['output']}")
        return result
    
    def run_cycle(self, observation: str) -> Dict[str, Any]:
        """Run a complete perceive-reason-act cycle"""
        print(f"\n{'='*50}")
        print(f"Agent Cycle: {self.name}")
        print(f"{'='*50}")
        
        # Step 1: Perceive
        perception = self.perceive(observation)
        
        # Step 2: Reason
        action = self.reason(perception)
        
        # Step 3: Act
        result = self.act(action, {'observation': observation})
        
        return {
            'perception': perception,
            'action': action,
            'result': result
        }
    
    def get_memory(self) -> List[Dict[str, Any]]:
        """Get agent's memory"""
        return self.memory
    
    def get_status(self) -> Dict[str, Any]:
        """Get current agent status"""
        return {
            'name': self.name,
            'goal': self.goal,
            'state': self.state,
            'memory_entries': len(self.memory),
            'timestamp': datetime.now().isoformat()
        }

def main():
    """Example usage of simple agent"""
    print("=" * 60)
    print("Simple AI Agent Example")
    print("=" * 60)
    
    # Create an agent
    agent = SimpleAgent(
        name="AssistantBot",
        goal="Help users with their tasks"
    )
    
    # Run agent cycles
    observations = [
        "User requested: Calculate 2 + 2",
        "Error occurred in the system",
        "User asked: What is the weather today?",
        "Task completed successfully"
    ]
    
    for obs in observations:
        cycle_result = agent.run_cycle(obs)
        print()
    
    # Show agent status
    print("\n" + "=" * 60)
    print("Agent Status")
    print("=" * 60)
    status = agent.get_status()
    print(json.dumps(status, indent=2))
    
    print(f"\nMemory entries: {len(agent.get_memory())}")

if __name__ == "__main__":
    main()
