# 🤖 Agentic AI Projects

Agentic AI refers to AI systems that can take actions, make decisions, and automate tasks autonomously - going beyond just answering questions.

---

## 📚 Projects (In Order of Difficulty)

| # | Project | What You'll Learn |
|---|---------|-------------------|
| 01 | Intro to Agents | What agents are and how they work |
| 02 | Tool-Using Agent | Build an agent that uses tools |
| 03 | DevOps Agent | AI assistant for DevOps tasks |
| 04 | Multi-Agent System | Agents working together |

---

## 🎯 What is an AI Agent?

**Regular AI (ChatBot):**
```
User: "What's the weather?"
AI: "I don't have access to real-time weather. You can check weather.com"
```

**AI Agent:**
```
User: "What's the weather?"
Agent: *Uses weather API tool*
Agent: "It's currently 72°F and sunny in your location"
```

**Key difference:** Agents can **take actions**, not just respond!

---

## 🔧 Agent Components

```
┌─────────────────────────────────────────────────────────────────┐
│                          AI AGENT                                │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   ┌──────────────┐                                              │
│   │     LLM      │  The "brain" - understands requests          │
│   │  (GPT, etc)  │  and decides what to do                      │
│   └──────────────┘                                              │
│          │                                                       │
│          ▼                                                       │
│   ┌──────────────┐                                              │
│   │    Tools     │  Actions the agent can take:                 │
│   │              │  - Search the web                            │
│   │              │  - Run code                                  │
│   │              │  - Call APIs                                 │
│   │              │  - Read/write files                          │
│   └──────────────┘                                              │
│          │                                                       │
│          ▼                                                       │
│   ┌──────────────┐                                              │
│   │   Memory     │  Remembers context and past actions          │
│   └──────────────┘                                              │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🛠️ Frameworks You'll Learn

| Framework | Use Case | Complexity |
|-----------|----------|------------|
| **LangChain** | General-purpose agents | Medium |
| **CrewAI** | Multi-agent collaboration | Medium |
| **AutoGen** | Conversational agents | Medium |
| **Custom** | Simple tool-using agents | Easy |

---

## ⚠️ Important Notes

### API Keys Required

Most AI agents need API keys:
- **OpenAI API key** - For GPT models
- **Anthropic API key** - For Claude models
- **Or use local models** - Ollama, llama.cpp

### Costs

Using cloud LLMs costs money:
- GPT-4: ~$0.03 per 1K tokens
- GPT-3.5: ~$0.002 per 1K tokens
- Local models: Free but need good hardware

### Safety

Agents can take real actions:
- Be careful with file system access
- Don't give agents access to production systems
- Test in sandboxed environments

---

## 🏁 Start Here

1. **Project 01** - Understand agent concepts
2. **Project 02** - Build your first agent with tools
3. **Project 03** - DevOps-specific agent (practical!)
4. **Project 04** - Multiple agents working together

Each project has its own README with step-by-step instructions!
