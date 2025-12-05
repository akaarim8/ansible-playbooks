# Agent Types

Different types of agents for different purposes.

## Agent Types

### 1. Reasoning Agent (`reasoning-agent.py`)

Uses chain-of-thought reasoning to solve problems step by step.

**Use cases:**
- Math problems
- Logic puzzles
- Complex analysis

**Key feature:** Breaks problems into reasoning steps

### 2. Planning Agent (`planning-agent.py`)

Creates multi-step plans and executes them in order.

**Use cases:**
- Project management
- Task automation
- Complex workflows

**Key features:**
- Task dependencies
- Sequential execution
- Progress tracking

## Choosing an Agent Type

- **Simple tasks**: Use basic agent
- **Complex reasoning**: Use reasoning agent
- **Multi-step tasks**: Use planning agent
- **Tool-heavy tasks**: Use agent with tools

## Combining Agents

You can combine different agent types:
- Planning agent creates plan
- Reasoning agent solves each step
- Tool agent executes actions

## Next Steps

1. Implement with real LLM (OpenAI, Anthropic)
2. Add memory/context management
3. Implement retry logic
4. Add monitoring and logging
