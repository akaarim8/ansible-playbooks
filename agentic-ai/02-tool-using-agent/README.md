# 🔧 Project 02: Tool-Using Agent

## What You'll Build

A simple AI agent that can use tools to:
- Do math calculations
- Get current date/time
- Search a knowledge base
- Run simple Python code

---

## 🎯 Learning Goals

1. Define tools for agents
2. Implement the agent loop
3. Parse LLM responses for tool calls
4. Handle tool results

---

## 📁 Project Files

```
02-tool-using-agent/
├── simple_agent.py       # Agent without external dependencies
├── langchain_agent.py    # Agent using LangChain
├── tools.py              # Tool definitions
├── requirements.txt
└── README.md
```

---

## 🚀 Quick Start

### Option 1: Run Without API Keys (Mock Mode)

```bash
cd 02-tool-using-agent
python simple_agent.py
```

### Option 2: With OpenAI API

```bash
# Set your API key
export OPENAI_API_KEY="your-key-here"

# Run the agent
python simple_agent.py
```

---

## 📝 How It Works

### Step 1: Define Tools

```python
# Each tool is a function with a description
tools = {
    "calculator": {
        "description": "Calculate math expressions. Input: math expression string",
        "function": lambda expr: eval(expr)  # Simple calculator
    },
    "get_time": {
        "description": "Get current date and time. No input needed.",
        "function": lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
}
```

### Step 2: Create Prompt

```python
system_prompt = """
You are an AI assistant with access to these tools:

1. calculator: Calculate math expressions
   Usage: {"tool": "calculator", "input": "2 + 2"}

2. get_time: Get current date and time
   Usage: {"tool": "get_time", "input": ""}

When you need to use a tool, respond with JSON in this format:
{"tool": "tool_name", "input": "tool_input"}

When you have the final answer, respond normally without JSON.
"""
```

### Step 3: Agent Loop

```python
def run_agent(user_input):
    messages = [{"role": "user", "content": user_input}]
    
    while True:
        # Get LLM response
        response = get_llm_response(messages)
        
        # Check if response contains a tool call
        if contains_tool_call(response):
            tool_name, tool_input = parse_tool_call(response)
            
            # Execute the tool
            result = tools[tool_name]["function"](tool_input)
            
            # Add result to messages
            messages.append({
                "role": "assistant",
                "content": f"Tool result: {result}"
            })
        else:
            # No tool call = final answer
            return response
```

---

## 🎮 Example Interactions

**User:** "What is 25 * 4 + 10?"

**Agent:**
```
Thinking: I need to calculate this math expression.

Using tool: calculator
Input: "25 * 4 + 10"

Tool result: 110

Answer: 25 * 4 + 10 equals 110.
```

---

**User:** "What time is it, and what will the time be in 2 hours?"

**Agent:**
```
Thinking: I'll get the current time first.

Using tool: get_time
Tool result: "2024-12-05 14:30:00"

Thinking: Now I'll calculate 2 hours from now.

Using tool: calculator
Input: "14 + 2"
Tool result: 16

Answer: It's currently 2:30 PM. In 2 hours, it will be 4:30 PM.
```

---

## 🛠️ Adding New Tools

To add a new tool:

```python
# 1. Create the function
def search_web(query: str) -> str:
    """Search the web for information."""
    # Your search logic here
    return f"Search results for: {query}"

# 2. Register it in the tools dict
tools["search_web"] = {
    "description": "Search the web. Input: search query",
    "function": search_web
}

# 3. Update the system prompt
```

---

## ⚠️ Safety Tips

1. **Never use eval() with untrusted input** (we use it here for demo only)
2. **Limit tool permissions** - don't give agents access to everything
3. **Validate tool inputs** before executing
4. **Log all actions** for debugging and auditing

---

## ✅ Success Checklist

- [ ] Agent runs without errors
- [ ] Calculator tool works
- [ ] Time tool works
- [ ] Agent knows when to use which tool
- [ ] Agent provides final answers

---

## 🎓 What You Learned

1. **Tool definition** - Functions with descriptions
2. **Agent loop** - Think → Act → Observe
3. **Response parsing** - Extract tool calls from LLM output
4. **Tool execution** - Run tools and feed results back

---

## 🔜 Next Steps

Move on to **Project 03: DevOps Agent** to build a practical agent!
