"""
Simple Multi-Agent System
Demonstrates multiple agents working together.
"""

import json
import os
from typing import Dict, List, Optional
from dataclasses import dataclass
from enum import Enum


class AgentRole(Enum):
    COORDINATOR = "coordinator"
    RESEARCHER = "researcher"
    WRITER = "writer"
    REVIEWER = "reviewer"


@dataclass
class Message:
    """Message passed between agents."""
    sender: str
    content: str
    metadata: Dict = None


@dataclass
class Task:
    """A task to be completed by an agent."""
    description: str
    assigned_to: AgentRole
    input_data: str = ""
    output: str = ""
    status: str = "pending"


class Agent:
    """Base agent class."""
    
    def __init__(self, role: AgentRole, description: str):
        self.role = role
        self.description = description
        self.messages: List[Message] = []
    
    def receive_message(self, message: Message):
        """Receive a message from another agent."""
        self.messages.append(message)
    
    def process_task(self, task: Task) -> str:
        """Process a task (override in subclasses)."""
        raise NotImplementedError


class ResearcherAgent(Agent):
    """Agent that researches topics."""
    
    def __init__(self):
        super().__init__(
            role=AgentRole.RESEARCHER,
            description="Finds and gathers information on topics"
        )
        
        # Mock knowledge base
        self.knowledge = {
            "python": "Python is a high-level programming language. "
                     "It's known for readability and simplicity. "
                     "Popular for web dev, data science, and automation.",
            "docker": "Docker is a containerization platform. "
                     "It packages applications with dependencies. "
                     "Enables consistent deployments across environments.",
            "kubernetes": "Kubernetes (K8s) orchestrates containers. "
                         "It manages scaling, deployment, and networking. "
                         "Created by Google, now open source.",
            "ai": "Artificial Intelligence enables machines to learn. "
                 "Includes machine learning, deep learning, and NLP. "
                 "Applications: chatbots, recommendations, automation."
        }
    
    def process_task(self, task: Task) -> str:
        """Research a topic."""
        topic = task.input_data.lower()
        
        results = []
        for key, value in self.knowledge.items():
            if key in topic or topic in key:
                results.append(value)
        
        if results:
            return f"Research findings:\n\n" + "\n\n".join(results)
        else:
            return f"Research findings:\n\nNo specific information found for '{topic}'. " \
                   "This is a general topic that would require more research."


class WriterAgent(Agent):
    """Agent that writes content."""
    
    def __init__(self):
        super().__init__(
            role=AgentRole.WRITER,
            description="Creates written content based on research"
        )
    
    def process_task(self, task: Task) -> str:
        """Write content based on research."""
        research = task.input_data
        
        # Simple content generation
        content = f"""# Article Draft

## Introduction
Based on our research, here's what you need to know.

## Key Points
{research}

## Summary
This article covered the main aspects of the topic. 
The information has been gathered from reliable sources.

## Next Steps
- Explore related topics
- Practice hands-on
- Stay updated with latest developments
"""
        return content


class ReviewerAgent(Agent):
    """Agent that reviews content."""
    
    def __init__(self):
        super().__init__(
            role=AgentRole.REVIEWER,
            description="Reviews and improves content quality"
        )
    
    def process_task(self, task: Task) -> str:
        """Review content."""
        content = task.input_data
        
        # Simple review simulation
        word_count = len(content.split())
        has_headers = '#' in content
        
        feedback = f"""## Review Feedback

**Word Count:** {word_count} words
**Has Structure:** {'Yes' if has_headers else 'No'}
**Readability:** Good

### Suggestions:
1. Consider adding more examples
2. The introduction could be more engaging
3. Overall structure is clear

### Verdict: ✅ Approved with minor suggestions

---

## Reviewed Content:
{content}
"""
        return feedback


class CoordinatorAgent(Agent):
    """Agent that coordinates other agents."""
    
    def __init__(self, agents: Dict[AgentRole, Agent]):
        super().__init__(
            role=AgentRole.COORDINATOR,
            description="Coordinates the workflow between agents"
        )
        self.agents = agents
    
    def run_workflow(self, user_request: str) -> str:
        """Run the multi-agent workflow."""
        
        print("\n" + "="*60)
        print("🎯 Multi-Agent Workflow Started")
        print("="*60)
        print(f"\n📝 Request: {user_request}\n")
        
        # Step 1: Research
        print("-"*40)
        print("📚 Step 1: Research Agent")
        print("-"*40)
        
        research_task = Task(
            description="Research the topic",
            assigned_to=AgentRole.RESEARCHER,
            input_data=user_request
        )
        
        researcher = self.agents[AgentRole.RESEARCHER]
        research_output = researcher.process_task(research_task)
        print(f"Output:\n{research_output[:300]}...")
        
        # Step 2: Write
        print("\n" + "-"*40)
        print("✍️ Step 2: Writer Agent")
        print("-"*40)
        
        writing_task = Task(
            description="Write content based on research",
            assigned_to=AgentRole.WRITER,
            input_data=research_output
        )
        
        writer = self.agents[AgentRole.WRITER]
        writing_output = writer.process_task(writing_task)
        print(f"Output:\n{writing_output[:300]}...")
        
        # Step 3: Review
        print("\n" + "-"*40)
        print("🔍 Step 3: Reviewer Agent")
        print("-"*40)
        
        review_task = Task(
            description="Review the content",
            assigned_to=AgentRole.REVIEWER,
            input_data=writing_output
        )
        
        reviewer = self.agents[AgentRole.REVIEWER]
        final_output = reviewer.process_task(review_task)
        print(f"Output:\n{final_output[:300]}...")
        
        print("\n" + "="*60)
        print("✅ Workflow Complete!")
        print("="*60)
        
        return final_output


def main():
    """Run the multi-agent demo."""
    print("="*60)
    print("👥 Multi-Agent System Demo")
    print("="*60)
    
    # Create agents
    agents = {
        AgentRole.RESEARCHER: ResearcherAgent(),
        AgentRole.WRITER: WriterAgent(),
        AgentRole.REVIEWER: ReviewerAgent()
    }
    
    # Create coordinator
    coordinator = CoordinatorAgent(agents)
    
    print("\nAvailable topics: python, docker, kubernetes, ai")
    print("Example: 'Write an article about Python'")
    print("Type 'quit' to exit\n")
    
    while True:
        try:
            user_input = input("\n👤 You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            if user_input:
                result = coordinator.run_workflow(user_input)
                print("\n📄 Final Result:")
                print(result)
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
