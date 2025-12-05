# 🤖 Project 01: Introduction to AI Agents

## What are AI Agents?

**In simple terms:** AI agents are programs that use AI (like ChatGPT) to understand tasks and then take actions to complete them.

Think of an agent like a helpful assistant that can:
1. **Understand** what you want
2. **Plan** how to do it
3. **Execute** actions using tools
4. **Verify** the result

---

## 🎯 What You'll Learn

1. The difference between chatbots and agents
2. Core concepts: LLM, Tools, Memory, Reasoning
3. The agent loop: Think → Act → Observe
4. When to use agents vs. simple automation

---

## 📊 Chatbot vs. Agent

| Feature | Chatbot | Agent |
|---------|---------|-------|
| **Purpose** | Answer questions | Complete tasks |
| **Actions** | None (just responds) | Uses tools |
| **Memory** | Limited | Remembers context |
| **Reasoning** | Single response | Multi-step planning |
| **Example** | "What is Python?" | "Create a Python script that..." |

---

## 🔄 The Agent Loop

Agents follow a loop called **ReAct** (Reasoning + Acting):

```
┌─────────────────────────────────────────────────────────────────┐
│                         AGENT LOOP                               │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
          ┌────────│   User Request  │
          │        └─────────────────┘
          │                 │
          │                 ▼
          │        ┌─────────────────┐
          │        │   1. THINK      │  What do I need to do?
          │        │   (Reason)      │  What tools do I need?
          │        └─────────────────┘
          │                 │
          │                 ▼
          │        ┌─────────────────┐
          │        │   2. ACT        │  Use a tool or take action
          │        │   (Execute)     │
          │        └─────────────────┘
          │                 │
          │                 ▼
          │        ┌─────────────────┐
          │        │   3. OBSERVE    │  What was the result?
          │        │   (Evaluate)    │  Am I done?
          │        └─────────────────┘
          │                 │
          │      No         ▼         Yes
          └─────────── Task Done? ────────────▶ Final Answer
```

---

## 🛠️ Example Agent Interaction

**User:** "What's the current stock price of Apple?"

**Agent Thinking:**
```
1. THINK: User wants Apple stock price. I need real-time data.
         I have a "stock_price" tool. I'll use it.

2. ACT:   Using stock_price tool with symbol="AAPL"

3. OBSERVE: Tool returned {"symbol": "AAPL", "price": 185.50}

4. THINK: I have the answer. Task complete.

5. RESPOND: "Apple (AAPL) is currently trading at $185.50"
```

---

## 🔧 Core Components

### 1. LLM (Language Model)
The "brain" that understands language and makes decisions.
- OpenAI GPT-4
- Anthropic Claude
- Local models (Llama, Mistral)

### 2. Tools
Functions the agent can call:
```python
# Example tool
def search_web(query: str) -> str:
    """Search the web for information."""
    # ... search logic ...
    return results
```

### 3. Memory
Stores conversation history and context:
```python
memory = [
    {"role": "user", "content": "Find Python tutorials"},
    {"role": "assistant", "content": "I found these tutorials..."},
    {"role": "user", "content": "Show me the first one"}  # Agent remembers context
]
```

### 4. Prompt Template
Instructions that guide the agent:
```
You are a helpful assistant with access to these tools:
- search_web: Search the internet
- calculate: Do math calculations
- run_code: Execute Python code

When given a task:
1. Think about what tool to use
2. Use the tool
3. Provide the answer
```

---

## 🚀 Simple Agent Example

```python
# Simplified agent pseudocode
class SimpleAgent:
    def __init__(self, llm, tools):
        self.llm = llm
        self.tools = tools
        self.memory = []
    
    def run(self, user_input):
        # Add user input to memory
        self.memory.append({"role": "user", "content": user_input})
        
        while True:
            # THINK: Ask LLM what to do
            response = self.llm.chat(
                system="You are an agent with these tools...",
                messages=self.memory
            )
            
            if response.contains_tool_call:
                # ACT: Execute the tool
                tool_name = response.tool_name
                tool_args = response.tool_args
                result = self.tools[tool_name](**tool_args)
                
                # OBSERVE: Add result to memory
                self.memory.append({"role": "tool", "content": result})
            else:
                # Task complete, return answer
                return response.content
```

---

## ✅ When to Use Agents

**Use Agents When:**
- Task requires multiple steps
- Need real-time information
- Task involves decision-making
- Need to interact with external systems

**Don't Use Agents When:**
- Simple question-answering
- Task can be done with a simple script
- You need 100% reliability
- Speed is critical (agents add latency)

---

## 🎓 Key Takeaways

1. **Agents = LLM + Tools + Memory**
2. **ReAct loop:** Think → Act → Observe
3. **Tools** let agents interact with the real world
4. **Memory** maintains context across steps
5. Use agents for **complex, multi-step tasks**

---

## 🔜 Next Steps

Move on to **Project 02: Tool-Using Agent** to build your first agent!
