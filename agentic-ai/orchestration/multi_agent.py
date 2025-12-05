#!/usr/bin/env python3
"""
Multi-Agent Orchestration
Coordinates multiple agents to work together on complex tasks
"""

from typing import Dict, List, Any
from datetime import datetime
import json

class AgentOrchestrator:
    """Orchestrates multiple agents to work together"""
    
    def __init__(self):
        """Initialize orchestrator"""
        self.agents: Dict[str, Any] = {}
        self.task_queue = []
        self.completed_tasks = []
        
    def register_agent(self, name: str, agent: Any):
        """Register an agent with the orchestrator"""
        self.agents[name] = agent
        print(f"[Orchestrator] Registered agent: {name}")
    
    def assign_task(self, task: Dict[str, Any]) -> str:
        """Assign a task to an appropriate agent"""
        task_type = task.get('type', 'general')
        task_description = task.get('description', '')
        
        # Simple task routing logic
        if 'calculate' in task_description.lower() or 'math' in task_description.lower():
            assigned_agent = 'calculator_agent'
        elif 'search' in task_description.lower():
            assigned_agent = 'search_agent'
        elif 'analyze' in task_description.lower():
            assigned_agent = 'analysis_agent'
        else:
            assigned_agent = 'general_agent'
        
        # Check if agent exists
        if assigned_agent not in self.agents:
            # Fallback to first available agent
            if self.agents:
                assigned_agent = list(self.agents.keys())[0]
            else:
                return None
        
        task['assigned_agent'] = assigned_agent
        task['status'] = 'assigned'
        task['assigned_at'] = datetime.now().isoformat()
        
        return assigned_agent
    
    def execute_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a task using assigned agent"""
        agent_name = task.get('assigned_agent')
        
        if not agent_name or agent_name not in self.agents:
            return {
                'error': f'Agent {agent_name} not found',
                'task': task
            }
        
        agent = self.agents[agent_name]
        task['status'] = 'executing'
        task['started_at'] = datetime.now().isoformat()
        
        print(f"[Orchestrator] Executing task '{task.get('description')}' with {agent_name}")
        
        # Execute task (assumes agent has execute_task method)
        if hasattr(agent, 'execute_task'):
            result = agent.execute_task(task.get('description', ''))
        else:
            result = {'output': f'Task executed by {agent_name}'}
        
        task['result'] = result
        task['status'] = 'completed'
        task['completed_at'] = datetime.now().isoformat()
        
        self.completed_tasks.append(task)
        return result
    
    def coordinate_workflow(self, workflow: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Coordinate a workflow of multiple tasks"""
        print("\n" + "=" * 60)
        print("Coordinating Workflow")
        print("=" * 60)
        
        results = []
        
        for i, task in enumerate(workflow, 1):
            print(f"\nStep {i}/{len(workflow)}: {task.get('description', 'Unknown task')}")
            
            # Assign task
            agent_name = self.assign_task(task)
            if not agent_name:
                results.append({
                    'task': task,
                    'error': 'No agent available'
                })
                continue
            
            # Execute task
            result = self.execute_task(task)
            results.append({
                'task': task,
                'result': result
            })
        
        return results
    
    def get_status(self) -> Dict[str, Any]:
        """Get orchestrator status"""
        return {
            'agents_registered': len(self.agents),
            'agent_names': list(self.agents.keys()),
            'tasks_completed': len(self.completed_tasks),
            'timestamp': datetime.now().isoformat()
        }

# Simple agent classes for demonstration
class CalculatorAgent:
    def __init__(self):
        self.name = "CalculatorAgent"
    
    def execute_task(self, task: str):
        import re
        numbers = re.findall(r'\d+', task)
        if len(numbers) >= 2:
            a, b = int(numbers[0]), int(numbers[1])
            if '+' in task:
                return {'result': a + b, 'operation': 'addition'}
        return {'result': 'Unable to calculate'}

class SearchAgent:
    def __init__(self):
        self.name = "SearchAgent"
    
    def execute_task(self, task: str):
        query = task.replace('search', '').replace('find', '').strip()
        return {'results': f"Found results for: {query}"}

class AnalysisAgent:
    def __init__(self):
        self.name = "AnalysisAgent"
    
    def execute_task(self, task: str):
        return {'analysis': f"Analysis of: {task}"}

def main():
    """Example of multi-agent orchestration"""
    print("=" * 60)
    print("Multi-Agent Orchestration Example")
    print("=" * 60)
    
    # Create orchestrator
    orchestrator = AgentOrchestrator()
    
    # Register agents
    orchestrator.register_agent('calculator_agent', CalculatorAgent())
    orchestrator.register_agent('search_agent', SearchAgent())
    orchestrator.register_agent('analysis_agent', AnalysisAgent())
    
    # Define workflow
    workflow = [
        {
            'type': 'calculation',
            'description': 'Calculate 25 + 17'
        },
        {
            'type': 'search',
            'description': 'Search for machine learning resources'
        },
        {
            'type': 'analysis',
            'description': 'Analyze the search results'
        },
        {
            'type': 'calculation',
            'description': 'Calculate 100 * 5'
        }
    ]
    
    # Coordinate workflow
    results = orchestrator.coordinate_workflow(workflow)
    
    # Show results
    print("\n" + "=" * 60)
    print("Workflow Results")
    print("=" * 60)
    for i, result in enumerate(results, 1):
        print(f"\nTask {i}:")
        print(json.dumps(result, indent=2))
    
    # Show orchestrator status
    print("\n" + "=" * 60)
    print("Orchestrator Status")
    print("=" * 60)
    status = orchestrator.get_status()
    print(json.dumps(status, indent=2))

if __name__ == "__main__":
    main()
