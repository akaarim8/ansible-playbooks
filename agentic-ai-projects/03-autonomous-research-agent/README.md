# Autonomous Research Agent

## Overview
Fully autonomous AI agent that can conduct in-depth research on any topic, synthesize information from multiple sources, and generate comprehensive reports with citations.

## What This Project Does
This is like having a personal research assistant that works 24/7. Give it any topic, and it will automatically search the web, read articles, take notes, verify facts, and write a detailed research report - all without you lifting a finger!

## Capabilities
- **Autonomous Planning**: Breaks down research into sub-tasks
- **Web Searching**: Finds relevant information online
- **Content Extraction**: Reads and summarizes web pages
- **Fact Verification**: Cross-checks information
- **Synthesis**: Combines findings into coherent report
- **Citation**: Tracks and includes sources
- **Iteration**: Refines based on information gaps

## How It Works

```
Topic Input
    ↓
Plan Research → Search Web → Extract Info → Analyze
    ↓              ↓            ↓            ↓
Questions?     Found?       Relevant?    Complete?
    ↓              ↓            ↓            ↓
Refine Plan    More Searches Store Notes  Generate Report
```

## Quick Start

```python
from research_agent import AutonomousResearchAgent

# Create agent
agent = AutonomousResearchAgent(
    model="gpt-4",
    max_iterations=10
)

# Conduct research
report = agent.research(
    topic="The impact of AI on healthcare",
    depth="comprehensive"  # or "quick", "detailed"
)

print(report)
```

## Complete Implementation

```python
# research_agent.py
from typing import List, Dict
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain.chat_models import ChatOpenAI
from langchain.tools import tool
from langchain.prompts import ChatPromptTemplate
from duckduckgo_search import DDGS
import requests
from bs4 import BeautifulSoup

class AutonomousResearchAgent:
    def __init__(self, model="gpt-4", max_iterations=10):
        self.llm = ChatOpenAI(model=model, temperature=0)
        self.max_iterations = max_iterations
        self.tools = self._create_tools()
        self.agent = self._create_agent()
        
    def _create_tools(self):
        """Create research tools"""
        
        @tool
        def search_web(query: str) -> str:
            """Search the web for information. Use for finding articles, papers, and general information."""
            try:
                ddgs = DDGS()
                results = ddgs.text(query, max_results=5)
                formatted = []
                for r in results:
                    formatted.append(f"Title: {r['title']}\nURL: {r['href']}\nSnippet: {r['body']}\n")
                return "\n---\n".join(formatted)
            except Exception as e:
                return f"Search error: {e}"
        
        @tool
        def read_webpage(url: str) -> str:
            """Read and extract text content from a webpage. Use to get full details from a specific URL."""
            try:
                response = requests.get(url, timeout=10)
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Remove script and style elements
                for script in soup(["script", "style"]):
                    script.decompose()
                
                # Get text
                text = soup.get_text()
                
                # Clean up
                lines = (line.strip() for line in text.splitlines())
                chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
                text = ' '.join(chunk for chunk in chunks if chunk)
                
                # Limit length
                return text[:5000]
            except Exception as e:
                return f"Error reading webpage: {e}"
        
        @tool
        def take_notes(notes: str) -> str:
            """Save important information for the final report. Use to store key findings, facts, and insights."""
            if not hasattr(self, 'notes'):
                self.notes = []
            self.notes.append(notes)
            return f"Notes saved. Total notes: {len(self.notes)}"
        
        @tool
        def create_subsections(topic: str) -> str:
            """Break down a research topic into specific subsections to investigate. Returns suggested subtopics."""
            prompt = f"""Break down this research topic into 4-6 specific subtopics that should be investigated:
            
Topic: {topic}

For each subtopic, provide:
1. Subtopic name
2. Key questions to answer
3. Why it's important

Format as a list."""
            
            result = self.llm.invoke(prompt)
            return result.content
        
        return [search_web, read_webpage, take_notes, create_subsections]
    
    def _create_agent(self):
        """Create the research agent"""
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an autonomous research agent. Your goal is to conduct thorough, accurate research on any given topic.

Your workflow:
1. Understand the research topic
2. Break it into subtopics if needed
3. Search for information on each subtopic
4. Read relevant webpages for details
5. Take notes on important findings
6. Verify information from multiple sources
7. Continue until you have comprehensive information
8. Generate a detailed report with citations

Be thorough, critical, and cite your sources. If information conflicts, note it."""),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}")
        ])
        
        agent = create_openai_tools_agent(self.llm, self.tools, prompt)
        
        return AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=True,
            max_iterations=self.max_iterations,
            handle_parsing_errors=True
        )
    
    def research(self, topic: str, depth: str = "comprehensive") -> str:
        """Conduct autonomous research"""
        
        self.notes = []  # Reset notes
        
        # Depth-based instructions
        depth_instructions = {
            "quick": "Provide a brief overview with key facts",
            "detailed": "Provide detailed analysis with multiple perspectives",
            "comprehensive": "Provide exhaustive research covering all aspects, controversies, and future implications"
        }
        
        instruction = depth_instructions.get(depth, depth_instructions["comprehensive"])
        
        # Execute research
        result = self.agent.invoke({
            "input": f"""Research this topic: {topic}
            
Depth required: {instruction}

Requirements:
- Search multiple sources
- Read key articles/pages
- Take notes on important findings
- Verify facts from multiple sources
- Note any controversies or disagreements
- Include statistics and examples where relevant

Once you have sufficient information, provide a comprehensive research report with:
1. Executive Summary
2. Background/Context
3. Key Findings (organized by theme)
4. Analysis
5. Conclusions
6. Sources/Citations"""
        })
        
        return result["output"]
    
    def get_research_notes(self) -> List[str]:
        """Get all notes taken during research"""
        return getattr(self, 'notes', [])

# Example usage
if __name__ == "__main__":
    agent = AutonomousResearchAgent()
    
    topic = "The environmental impact of cryptocurrency mining"
    
    print(f"Starting autonomous research on: {topic}\n")
    print("=" * 60)
    
    report = agent.research(topic, depth="comprehensive")
    
    print("\n" + "=" * 60)
    print("RESEARCH REPORT")
    print("=" * 60)
    print(report)
    
    print("\n" + "=" * 60)
    print("RESEARCH NOTES")
    print("=" * 60)
    for i, note in enumerate(agent.get_research_notes(), 1):
        print(f"\n{i}. {note}")
```

## Advanced Features

### 1. Iterative Refinement
```python
def research_with_refinement(self, topic: str, quality_threshold: float = 8.0):
    """Research with quality checks and refinement"""
    
    for iteration in range(3):
        # Conduct research
        report = self.research(topic)
        
        # Evaluate quality
        quality = self.evaluate_quality(report)
        
        if quality >= quality_threshold:
            return report
        
        # Identify gaps
        gaps = self.identify_gaps(report)
        
        # Research gaps
        topic = f"{topic}. Focus on: {', '.join(gaps)}"
    
    return report
```

### 2. Multi-Source Verification
```python
@tool
def verify_fact(claim: str) -> str:
    """Verify a claim by checking multiple sources"""
    
    # Search for the claim
    results = search_web(claim)
    
    # Check multiple sources
    confirmations = 0
    contradictions = 0
    
    for result in results[:5]:
        content = read_webpage(result['url'])
        
        # Use LLM to check if content confirms or contradicts
        verdict = llm.invoke(f"Does this content confirm or contradict: {claim}\n\nContent: {content}")
        
        if "confirm" in verdict.lower():
            confirmations += 1
        elif "contradict" in verdict.lower():
            contradictions += 1
    
    if confirmations > contradictions:
        return f"VERIFIED: {confirmations} sources confirm, {contradictions} contradict"
    else:
        return f"UNVERIFIED: {confirmations} sources confirm, {contradictions} contradict"
```

### 3. Specialized Research Modes
```python
class SpecializedResearchAgent(AutonomousResearchAgent):
    def scientific_research(self, topic: str):
        """Research with focus on peer-reviewed sources"""
        return self.research(f"{topic} site:scholar.google.com OR site:pubmed.gov")
    
    def news_research(self, topic: str):
        """Research recent news"""
        return self.research(f"{topic} site:news.google.com after:2023")
    
    def comparative_research(self, topics: List[str]):
        """Compare multiple topics"""
        reports = [self.research(topic) for topic in topics]
        return self.synthesize_comparison(reports)
```

## Real-World Use Cases

### 1. Market Research
```python
agent = AutonomousResearchAgent()

report = agent.research("""
Conduct market research on electric vehicle charging infrastructure:
- Current market size and growth
- Key players and market share
- Technology trends
- Regulatory landscape
- Consumer adoption barriers
- Investment opportunities
""")
```

### 2. Competitive Analysis
```python
report = agent.research("""
Analyze the competitive landscape for AI code assistants:
- Major products (GitHub Copilot, Cursor, Codeium, etc.)
- Feature comparison
- Pricing strategies
- Market positioning
- User sentiment
- Future trends
""")
```

### 3. Due Diligence
```python
report = agent.research("""
Conduct due diligence on [Company Name]:
- Business model and revenue streams
- Financial health
- Leadership team background
- Market position and competitors
- Recent news and controversies
- Growth prospects and risks
""")
```

## Integration with Document Storage

```python
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings

class PersistentResearchAgent(AutonomousResearchAgent):
    def __init__(self):
        super().__init__()
        self.vectorstore = Chroma(
            persist_directory="./research_db",
            embedding_function=OpenAIEmbeddings()
        )
    
    def research_with_memory(self, topic: str):
        """Research using past research as context"""
        
        # Check existing research
        existing = self.vectorstore.similarity_search(topic, k=3)
        
        context = "\n".join([doc.page_content for doc in existing])
        
        # Research with context
        enhanced_topic = f"{topic}\n\nExisting knowledge:\n{context}"
        report = self.research(enhanced_topic)
        
        # Store new research
        self.vectorstore.add_texts([report], metadatas=[{"topic": topic}])
        
        return report
```

## Best Practices

### Research Quality
- **Multiple Sources**: Always verify with 3+ sources
- **Source Quality**: Prioritize authoritative sources
- **Recency**: Check publication dates
- **Bias Check**: Note potential biases in sources
- **Fact Verification**: Cross-reference statistics

### Agent Optimization
- **Clear Instructions**: Specific, actionable prompts
- **Tool Selection**: Only essential tools
- **Iteration Limits**: Prevent infinite loops
- **Error Handling**: Graceful failures
- **Progress Tracking**: Log steps taken

### Output Quality
- **Structure**: Clear sections and headings
- **Citations**: Proper source attribution
- **Objectivity**: Present multiple viewpoints
- **Clarity**: Accessible language
- **Actionability**: Clear takeaways

## Monitoring & Logging

```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MonitoredResearchAgent(AutonomousResearchAgent):
    def research(self, topic: str):
        logger.info(f"Starting research: {topic}")
        
        start_time = time.time()
        result = super().research(topic)
        duration = time.time() - start_time
        
        logger.info(f"Research completed in {duration:.2f}s")
        logger.info(f"Sources consulted: {len(self.notes)}")
        
        return result
```

## Cost Management
- Set max_iterations to limit API calls
- Use caching for repeated searches
- Implement rate limiting
- Use cheaper models for initial searches
- Store and reuse research

## Limitations & Considerations
- **Real-time Data**: May miss breaking news
- **Paywalls**: Can't access paid content
- **Complex Analysis**: May need human verification
- **Bias**: Can inherit source biases
- **Cost**: Can be expensive for deep research
