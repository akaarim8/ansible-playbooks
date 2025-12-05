#!/usr/bin/env python3
"""
Planning Agent
An agent that creates and executes multi-step plans.
"""

from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum

class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"

@dataclass
class Task:
    """Represents a task in a plan."""
    id: int
    description: str
    status: TaskStatus = TaskStatus.PENDING
    result: Optional[str] = None
    dependencies: List[int] = None
    
    def __post_init__(self):
        if self.dependencies is None:
            self.dependencies = []

class PlanningAgent:
    """An agent that creates and executes plans."""
    
    def __init__(self, name: str = "Planner"):
        self.name = name
        self.plan: List[Task] = []
        self.execution_history: List[Dict[str, Any]] = []
    
    def create_plan(self, goal: str) -> List[Task]:
        """
        Create a plan to achieve a goal.
        In production, this would use an LLM to break down the goal.
        """
        print(f"[{self.name}] Goal: {goal}")
        print(f"[{self.name}] Creating plan...\n")
        
        # Example plan (in production, LLM generates this)
        tasks = [
            Task(1, "Understand the goal", dependencies=[]),
            Task(2, "Gather required information", dependencies=[1]),
            Task(3, "Prepare resources", dependencies=[1]),
            Task(4, "Execute main task", dependencies=[2, 3]),
            Task(5, "Verify completion", dependencies=[4]),
        ]
        
        self.plan = tasks
        
        print(f"[{self.name}] Plan created with {len(tasks)} tasks:")
        for task in tasks:
            deps = f" (depends on: {task.dependencies})" if task.dependencies else ""
            print(f"  {task.id}. {task.description}{deps}")
        
        return tasks
    
    def can_execute(self, task: Task) -> bool:
        """Check if a task can be executed (dependencies met)."""
        if not task.dependencies:
            return True
        
        completed_deps = [
            t.id for t in self.plan
            if t.id in task.dependencies and t.status == TaskStatus.COMPLETED
        ]
        
        return len(completed_deps) == len(task.dependencies)
    
    def execute_task(self, task: Task) -> str:
        """Execute a single task."""
        task.status = TaskStatus.IN_PROGRESS
        print(f"\n[{self.name}] Executing task {task.id}: {task.description}")
        
        # In production, this would use tools/LLM to actually do the task
        # For now, simulate execution
        result = f"Task {task.id} completed successfully"
        
        task.status = TaskStatus.COMPLETED
        task.result = result
        
        print(f"[{self.name}] ✅ Task {task.id} completed")
        
        return result
    
    def execute_plan(self, goal: str) -> Dict[str, Any]:
        """Execute the entire plan."""
        print(f"\n{'='*50}")
        print(f"Planning Agent: {self.name}")
        print(f"{'='*50}\n")
        
        # Create plan
        self.create_plan(goal)
        
        # Execute tasks
        completed = 0
        max_iterations = len(self.plan) * 2  # Prevent infinite loops
        iteration = 0
        
        while completed < len(self.plan) and iteration < max_iterations:
            iteration += 1
            progress_made = False
            
            for task in self.plan:
                if task.status == TaskStatus.PENDING and self.can_execute(task):
                    self.execute_task(task)
                    completed += 1
                    progress_made = True
                    break
            
            if not progress_made:
                print(f"[{self.name}] ⚠️  No progress made, some tasks may be blocked")
                break
        
        # Summary
        success = all(t.status == TaskStatus.COMPLETED for t in self.plan)
        
        result = {
            "goal": goal,
            "tasks_total": len(self.plan),
            "tasks_completed": completed,
            "success": success,
            "plan": [
                {
                    "id": t.id,
                    "description": t.description,
                    "status": t.status.value,
                    "result": t.result
                }
                for t in self.plan
            ]
        }
        
        print(f"\n[{self.name}] Plan execution {'✅ SUCCESS' if success else '❌ FAILED'}")
        print(f"[{self.name}] Completed {completed}/{len(self.plan)} tasks")
        
        return result

def main():
    """Example usage."""
    agent = PlanningAgent()
    
    goals = [
        "Build a website",
        "Deploy an application",
        "Analyze sales data"
    ]
    
    for goal in goals:
        result = agent.execute_plan(goal)
        print(f"\n{'='*50}\n")

if __name__ == "__main__":
    main()
