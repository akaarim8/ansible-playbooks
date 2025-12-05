#!/usr/bin/env python3
"""
Multi-Agent System Example
Multiple agents working together to solve complex problems.
"""

from typing import List, Dict, Any
from dataclasses import dataclass
from enum import Enum

class AgentRole(Enum):
    COORDINATOR = "coordinator"
    RESEARCHER = "researcher"
    WRITER = "writer"
    REVIEWER = "reviewer"

@dataclass
class Agent:
    """Represents an agent in the system."""
    name: str
    role: AgentRole
    capabilities: List[str]
    status: str = "idle"

class MultiAgentSystem:
    """A system with multiple specialized agents."""
    
    def __init__(self):
        self.agents: List[Agent] = []
        self.task_queue: List[Dict[str, Any]] = []
        self.results: Dict[str, Any] = {}
    
    def add_agent(self, agent: Agent):
        """Add an agent to the system."""
        self.agents.append(agent)
        print(f"Added agent: {agent.name} ({agent.role.value})")
    
    def find_agent(self, role: AgentRole) -> Agent:
        """Find an agent by role."""
        for agent in self.agents:
            if agent.role == role:
                return agent
        return None
    
    def assign_task(self, task: Dict[str, Any], agent: Agent) -> str:
        """Assign a task to an agent."""
        agent.status = "working"
        print(f"\n[{agent.name}] Working on: {task['description']}")
        
        # Simulate agent work (in production, agents would actually do work)
        result = f"{agent.name} completed: {task['description']}"
        
        agent.status = "idle"
        return result
    
    def coordinate_task(self, task: str) -> Dict[str, Any]:
        """Coordinate multiple agents to complete a complex task."""
        print(f"\n{'='*50}")
        print(f"Multi-Agent System")
        print(f"Task: {task}")
        print(f"{'='*50}\n")
        
        # Step 1: Coordinator plans
        coordinator = self.find_agent(AgentRole.COORDINATOR)
        if coordinator:
            plan = self.assign_task(
                {"description": f"Plan approach for: {task}"},
                coordinator
            )
            print(f"Plan: {plan}\n")
        
        # Step 2: Researcher gathers information
        researcher = self.find_agent(AgentRole.RESEARCHER)
        if researcher:
            research = self.assign_task(
                {"description": f"Research information about: {task}"},
                researcher
            )
            print(f"Research: {research}\n")
        
        # Step 3: Writer creates content
        writer = self.find_agent(AgentRole.WRITER)
        if writer:
            content = self.assign_task(
                {"description": f"Write content based on research"},
                writer
            )
            print(f"Content: {content}\n")
        
        # Step 4: Reviewer checks quality
        reviewer = self.find_agent(AgentRole.REVIEWER)
        if reviewer:
            review = self.assign_task(
                {"description": f"Review and improve content"},
                reviewer
            )
            print(f"Review: {review}\n")
        
        # Combine results
        result = {
            "task": task,
            "plan": plan if coordinator else None,
            "research": research if researcher else None,
            "content": content if writer else None,
            "review": review if reviewer else None,
            "status": "completed"
        }
        
        self.results[task] = result
        return result

def main():
    """Example usage of multi-agent system."""
    
    # Create system
    system = MultiAgentSystem()
    
    # Add specialized agents
    system.add_agent(Agent("Alice", AgentRole.COORDINATOR, ["planning", "coordination"]))
    system.add_agent(Agent("Bob", AgentRole.RESEARCHER, ["web_search", "data_analysis"]))
    system.add_agent(Agent("Charlie", AgentRole.WRITER, ["writing", "editing"]))
    system.add_agent(Agent("Diana", AgentRole.REVIEWER, ["review", "quality_check"]))
    
    # Coordinate a complex task
    tasks = [
        "Create a blog post about AI",
        "Analyze market trends",
        "Write a technical report"
    ]
    
    for task in tasks:
        result = system.coordinate_task(task)
        print(f"\n{'='*50}\n")

if __name__ == "__main__":
    main()
