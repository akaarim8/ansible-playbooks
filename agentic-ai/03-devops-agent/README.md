# 🔧 Project 03: DevOps Agent

## What You'll Build

An AI agent specifically designed to help with DevOps tasks:
- Check system status
- Manage Docker containers
- View logs
- Run common operations
- Troubleshoot issues

---

## ⚠️ Safety First!

This agent can execute real commands. Use with caution:
- Run in a **test environment** first
- Never give it production credentials
- Review actions before confirming
- Log all operations

---

## 🎯 Capabilities

| Task | Example Command |
|------|-----------------|
| System info | "What's the disk usage?" |
| Docker | "List all running containers" |
| Logs | "Show the last 20 lines of nginx logs" |
| Processes | "What's using the most CPU?" |
| Network | "What ports are open?" |

---

## 📁 Project Files

```
03-devops-agent/
├── devops_agent.py       # Main agent
├── tools/
│   ├── system.py         # System tools
│   ├── docker.py         # Docker tools
│   └── logs.py           # Log tools
├── requirements.txt
└── README.md
```

---

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Set API key (optional - works with mock LLM too)
export OPENAI_API_KEY="your-key"

# Run the agent
python devops_agent.py
```

---

## 🛠️ Available Tools

### System Tools
```python
- get_disk_usage()      # Check disk space
- get_memory_usage()    # Check RAM usage
- get_cpu_usage()       # Check CPU usage
- get_uptime()          # System uptime
- list_processes()      # Running processes
```

### Docker Tools
```python
- list_containers()     # List all containers
- container_logs()      # Get container logs
- container_stats()     # Container resource usage
- list_images()         # List Docker images
```

### Log Tools
```python
- read_log_file()       # Read log files
- search_logs()         # Search for patterns
- tail_log()            # Last N lines
```

---

## 💬 Example Conversations

**User:** "Is there enough disk space?"

**Agent:**
```
Let me check the disk usage...

Using tool: get_disk_usage

Result:
  /     : 45% used (67GB / 150GB)
  /home : 62% used (124GB / 200GB)

Summary: You have good disk space available. 
The main partition is at 45% and /home is at 62%. 
No immediate action needed.
```

---

**User:** "Why is the server slow?"

**Agent:**
```
I'll check CPU, memory, and top processes...

Using tool: get_cpu_usage
Result: CPU: 85% used

Using tool: get_memory_usage  
Result: Memory: 92% used (7.4GB / 8GB)

Using tool: list_processes (top 5 by memory)
Result:
  1. mysql     - 2.1GB RAM
  2. java      - 1.8GB RAM
  3. nginx     - 0.5GB RAM

Analysis: Your server is slow because:
1. Memory is nearly full (92%)
2. CPU is high (85%)
3. MySQL is using a lot of memory (2.1GB)

Recommendations:
- Consider upgrading RAM
- Check if MySQL queries can be optimized
- Look for memory leaks in Java application
```

---

## 🔒 Safety Features

### 1. Command Whitelist
Only specific, safe commands are allowed:
```python
ALLOWED_COMMANDS = [
    "df", "free", "top", "ps", "uptime",
    "docker ps", "docker logs", "docker stats",
    "cat", "tail", "grep"  # Only for log files
]
```

### 2. Confirmation Required
Dangerous operations require confirmation:
```python
if command.is_dangerous():
    confirm = input("This will restart the service. Continue? (y/n): ")
    if confirm != 'y':
        return "Operation cancelled"
```

### 3. Logging
All actions are logged:
```python
logger.info(f"Agent executed: {command}")
logger.info(f"Result: {result}")
```

---

## 🎓 What You Learned

1. **Domain-specific agents** - Tailored for DevOps
2. **Safety patterns** - Whitelisting, confirmation, logging
3. **Tool organization** - Grouped by function
4. **Practical automation** - Real-world useful agent

---

## 🔜 Next Steps

Move on to **Project 04: Multi-Agent System** to see agents working together!
