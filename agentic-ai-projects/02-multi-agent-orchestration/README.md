# Multi-Agent Orchestration System

## Overview
Advanced multi-agent system using LangGraph and CrewAI where specialized AI agents collaborate to solve complex tasks through structured workflows.

## What This Project Does
Imagine a team of AI specialists - a researcher, a writer, a coder, and a manager - all working together on your project. Each agent has its own expertise and they coordinate to complete complex tasks that a single AI couldn't handle alone.

## Key Concepts

### What are AI Agents?
An AI agent is an autonomous system that:
- **Perceives**: Observes its environment (reads inputs, APIs, databases)
- **Thinks**: Reasons about what to do (using LLMs)
- **Acts**: Takes actions (calls tools, writes files, makes API requests)
- **Learns**: Improves from feedback

### Why Multi-Agent?
- **Specialization**: Each agent is expert in one domain
- **Parallelization**: Agents work simultaneously
- **Robustness**: If one fails, others continue
- **Complex Tasks**: Break down problems into sub-tasks
- **Scalability**: Add new agents for new capabilities

## Architecture

```
User Task
    ↓
Orchestrator (Manager Agent)
    ↓
┌─────────┬─────────┬─────────┬─────────┐
│Research │ Writer  │  Coder  │ Reviewer│
│ Agent   │  Agent  │  Agent  │  Agent  │
└────┬────┴────┬────┴────┬────┴────┬────┘
     │         │         │         │
     └─────────┴─────────┴─────────┘
              ↓
         Final Output
```

## Agent Types

### 1. Research Agent
- Web search and information gathering
- Document analysis
- Data extraction
- Fact verification

### 2. Writer Agent
- Content creation
- Summarization
- Report generation
- Documentation

### 3. Coder Agent
- Code generation
- Code review
- Debugging
- Test writing

### 4. Analyst Agent
- Data analysis
- Visualization
- Statistical analysis
- Insights generation

### 5. Manager Agent (Orchestrator)
- Task decomposition
- Agent coordination
- Quality control
- Decision making

## Project Structure
```
├── agents/
│   ├── researcher.py
│   ├── writer.py
│   ├── coder.py
│   ├── analyst.py
│   └── manager.py
├── tools/
│   ├── search_tool.py
│   ├── code_tool.py
│   └── data_tool.py
├── workflows/
│   ├── research_workflow.py
│   ├── content_workflow.py
│   └── coding_workflow.py
├── orchestrator.py
├── docker-compose.yml
└── examples/
    └── blog_post_generation.py
```

## Quick Start

### Using CrewAI

```python
# orchestrator.py
from crewai import Agent, Task, Crew, Process
from langchain.chat_models import ChatOpenAI
from langchain.tools import DuckDuckGoSearchRun

# Initialize LLM
llm = ChatOpenAI(model="gpt-4", temperature=0.7)

# Create agents
researcher = Agent(
    role="Research Analyst",
    goal="Find accurate and relevant information on given topics",
    backstory="""You are an expert researcher with years of experience 
    in gathering and analyzing information from multiple sources.""",
    tools=[DuckDuckGoSearchRun()],
    llm=llm,
    verbose=True
)

writer = Agent(
    role="Content Writer",
    goal="Create engaging, well-structured content",
    backstory="""You are a skilled writer who can take complex 
    information and turn it into clear, compelling content.""",
    llm=llm,
    verbose=True
)

editor = Agent(
    role="Editor",
    goal="Ensure content is polished, accurate, and engaging",
    backstory="""You are a meticulous editor with an eye for detail 
    and a passion for perfection.""",
    llm=llm,
    verbose=True
)

# Define tasks
research_task = Task(
    description="""Research the topic: {topic}
    - Find key facts and statistics
    - Identify main themes and trends
    - Gather expert opinions
    - Note credible sources""",
    agent=researcher,
    expected_output="Detailed research report with sources"
)

writing_task = Task(
    description="""Using the research, write a comprehensive article about {topic}
    - Create an engaging introduction
    - Develop main points with supporting evidence
    - Include relevant examples
    - Write a strong conclusion
    - Length: approximately 1000 words""",
    agent=writer,
    expected_output="Well-written article draft"
)

editing_task = Task(
    description="""Review and polish the article
    - Check for clarity and flow
    - Verify facts and sources
    - Improve readability
    - Fix any grammar or style issues
    - Ensure consistent tone""",
    agent=editor,
    expected_output="Polished, publication-ready article"
)

# Create crew
crew = Crew(
    agents=[researcher, writer, editor],
    tasks=[research_task, writing_task, editing_task],
    process=Process.sequential,  # Tasks run in order
    verbose=True
)

# Execute
result = crew.kickoff(inputs={"topic": "The Future of AI in Healthcare"})
print(result)
```

### Using LangGraph (More Control)

```python
# workflows/research_workflow.py
from langgraph.graph import StateGraph, END
from typing import TypedDict, List
import operator

# Define state
class AgentState(TypedDict):
    task: str
    research_findings: List[str]
    article_draft: str
    final_article: str
    feedback: List[str]

# Define agent functions
def research_agent(state: AgentState) -> AgentState:
    """Research the topic"""
    task = state["task"]
    
    # Simulate research (in real code, use search tools)
    findings = [
        f"Finding 1 about {task}",
        f"Finding 2 about {task}",
        f"Finding 3 about {task}"
    ]
    
    state["research_findings"] = findings
    return state

def writer_agent(state: AgentState) -> AgentState:
    """Write article based on research"""
    findings = state["research_findings"]
    
    # Generate article (in real code, use LLM)
    draft = f"Article based on: {', '.join(findings)}"
    
    state["article_draft"] = draft
    return state

def editor_agent(state: AgentState) -> AgentState:
    """Review and improve article"""
    draft = state["article_draft"]
    
    # Edit article (in real code, use LLM for editing)
    final = f"Edited version of: {draft}"
    
    state["final_article"] = final
    return state

def should_revise(state: AgentState) -> str:
    """Decide if article needs revision"""
    # In real implementation, use quality checks
    if len(state.get("feedback", [])) > 0:
        return "revise"
    return "end"

# Build workflow graph
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("research", research_agent)
workflow.add_node("write", writer_agent)
workflow.add_node("edit", editor_agent)

# Add edges
workflow.set_entry_point("research")
workflow.add_edge("research", "write")
workflow.add_edge("write", "edit")
workflow.add_conditional_edges(
    "edit",
    should_revise,
    {
        "revise": "write",  # Go back to writing
        "end": END          # Finish
    }
)

# Compile
app = workflow.compile()

# Run
result = app.invoke({
    "task": "Write about AI in healthcare",
    "research_findings": [],
    "article_draft": "",
    "final_article": "",
    "feedback": []
})

print(result["final_article"])
```

## Advanced Patterns

### 1. Hierarchical Agents
```python
# Manager delegates to specialized agents
class ManagerAgent:
    def __init__(self):
        self.research_agent = ResearchAgent()
        self.analyst_agent = AnalystAgent()
        self.writer_agent = WriterAgent()
    
    def execute_task(self, task: str):
        # Decompose task
        subtasks = self.decompose(task)
        
        # Assign to agents
        results = {}
        for subtask in subtasks:
            agent = self.select_agent(subtask)
            results[subtask] = agent.execute(subtask)
        
        # Synthesize results
        final_result = self.synthesize(results)
        return final_result
```

### 2. Parallel Execution
```python
import asyncio

async def parallel_research(topics: List[str]):
    """Research multiple topics in parallel"""
    tasks = [research_agent.async_execute(topic) for topic in topics]
    results = await asyncio.gather(*tasks)
    return results
```

### 3. Agent Communication
```python
class Message:
    def __init__(self, sender: str, receiver: str, content: str):
        self.sender = sender
        self.receiver = receiver
        self.content = content
        self.timestamp = datetime.now()

class MessageBus:
    def __init__(self):
        self.messages = []
    
    def send(self, message: Message):
        self.messages.append(message)
    
    def receive(self, agent_name: str) -> List[Message]:
        return [m for m in self.messages if m.receiver == agent_name]
```

### 4. Feedback Loops
```python
def workflow_with_feedback():
    """Iterative improvement with feedback"""
    max_iterations = 3
    current_result = None
    
    for i in range(max_iterations):
        # Generate
        current_result = writer_agent.generate(task)
        
        # Review
        feedback = reviewer_agent.review(current_result)
        
        # Check quality
        if feedback.score > 8.0:
            break
        
        # Improve based on feedback
        task = f"{task}\nFeedback: {feedback.comments}"
    
    return current_result
```

## Real-World Example: Blog Post Generation

```python
# examples/blog_post_generation.py
from crewai import Agent, Task, Crew, Process
from tools import SearchTool, ScrapeWebsiteTool

# Create specialized agents
seo_researcher = Agent(
    role="SEO Research Specialist",
    goal="Find trending topics and keywords",
    tools=[SearchTool(), ScrapeWebsiteTool()],
    backstory="Expert in SEO and content trends"
)

content_researcher = Agent(
    role="Content Researcher",
    goal="Gather detailed information on the topic",
    tools=[SearchTool()],
    backstory="Thorough researcher with attention to detail"
)

writer = Agent(
    role="Blog Writer",
    goal="Write engaging, SEO-optimized blog posts",
    backstory="Creative writer with SEO expertise"
)

editor = Agent(
    role="Editor",
    goal="Polish content for publication",
    backstory="Detail-oriented editor"
)

# Define workflow
tasks = [
    Task(
        description="Find trending AI topics and keywords",
        agent=seo_researcher
    ),
    Task(
        description="Research the chosen topic in depth",
        agent=content_researcher
    ),
    Task(
        description="Write a 1500-word blog post",
        agent=writer
    ),
    Task(
        description="Edit and finalize the post",
        agent=editor
    )
]

crew = Crew(
    agents=[seo_researcher, content_researcher, writer, editor],
    tasks=tasks,
    process=Process.sequential
)

result = crew.kickoff()
```

## Agent Tools

### Search Tool
```python
from langchain.tools import tool
from duckduckgo_search import DDGS

@tool
def search_web(query: str) -> str:
    """Search the web for information"""
    ddgs = DDGS()
    results = ddgs.text(query, max_results=5)
    return "\n".join([f"{r['title']}: {r['body']}" for r in results])
```

### Code Execution Tool
```python
@tool
def execute_python(code: str) -> str:
    """Execute Python code safely"""
    try:
        # Use restricted execution environment
        result = exec(code, {"__builtins__": {}}, {})
        return str(result)
    except Exception as e:
        return f"Error: {e}"
```

### File Tool
```python
@tool
def read_file(filepath: str) -> str:
    """Read content from a file"""
    with open(filepath, 'r') as f:
        return f.read()

@tool
def write_file(filepath: str, content: str) -> str:
    """Write content to a file"""
    with open(filepath, 'w') as f:
        f.write(content)
    return f"Written to {filepath}"
```

## Best Practices

### Agent Design
- **Single Responsibility**: Each agent has one clear purpose
- **Clear Instructions**: Detailed backstory and goals
- **Right Tools**: Give agents only tools they need
- **Validation**: Check agent outputs
- **Fallbacks**: Handle agent failures gracefully

### Orchestration
- **Task Decomposition**: Break complex tasks into steps
- **Dependencies**: Define clear task order
- **Checkpoints**: Save progress at key points
- **Monitoring**: Log agent activities
- **Timeouts**: Prevent infinite loops

### Performance
- **Parallel Execution**: Run independent agents simultaneously
- **Caching**: Cache common responses
- **Async Operations**: Use async for I/O operations
- **Load Balancing**: Distribute work across agents

## Monitoring & Debugging

```python
from langchain.callbacks import StdOutCallbackHandler

callback = StdOutCallbackHandler()

agent = Agent(
    role="Writer",
    goal="Write content",
    callbacks=[callback],  # Log all actions
    verbose=True
)
```

## Cost Optimization
- Use cheaper models for routine agents
- Implement request caching
- Batch similar requests
- Set reasonable token limits
- Use local models where possible

## Common Use Cases
- Content generation pipelines
- Code review and generation
- Data analysis workflows
- Research and reporting
- Customer support automation
- Business process automation
