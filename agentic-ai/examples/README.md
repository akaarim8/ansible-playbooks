# Agent Examples

Simple, beginner-friendly examples of agentic AI.

## Examples

### 1. Simple Agent (`simple-agent.py`)

A basic agent that demonstrates the core loop:
- **Think**: Plan what to do
- **Act**: Take action
- **Observe**: Check if it worked

**Run it:**
```bash
python simple-agent.py
```

### 2. Agent with Tools (`agent-with-tools.py`)

An agent that can use external tools:
- Calculator
- File operations
- Time/date
- Web search (mock)

**Run it:**
```bash
python agent-with-tools.py
```

## Understanding Agents

### Agent Loop

```
Task → Think → Act → Observe → [Complete or Retry]
```

1. **Task**: What needs to be done
2. **Think**: Agent plans approach
3. **Act**: Agent uses tools/APIs
4. **Observe**: Check if successful
5. **Repeat** if needed

### Key Concepts

- **Autonomy**: Agent works independently
- **Tool Use**: Can call external functions
- **Memory**: Remembers past interactions
- **Planning**: Breaks down complex tasks

## Next Steps

1. Modify the examples to add your own tools
2. Connect to a real LLM (OpenAI, Anthropic, etc.)
3. Add more sophisticated planning
4. Build multi-agent systems

## Real-World Implementation

For production, you'd use:
- **LangChain**: Agent framework
- **AutoGPT**: Autonomous agent
- **BabyAGI**: Task management
- **OpenAI Function Calling**: Tool integration
