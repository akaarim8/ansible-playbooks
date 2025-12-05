# Agent Tools

Tools that agents can use to interact with the world.

## What are Tools?

Tools are functions/APIs that agents can call to:
- Read/write files
- Search the web
- Make API calls
- Execute code
- Interact with databases

## Common Tools

### 1. File Operations
- Read files
- Write files
- List directories
- Search files

### 2. Web Tools
- Web search
- HTTP requests
- Web scraping
- API calls

### 3. Code Execution
- Run Python code
- Execute shell commands
- Run scripts

### 4. Database Tools
- Query databases
- Update records
- Run migrations

### 5. Communication
- Send emails
- Slack messages
- Notifications

## Tool Design Principles

### 1. Clear Descriptions
Tools should describe what they do clearly so the agent knows when to use them.

### 2. Error Handling
Tools should handle errors gracefully and return useful messages.

### 3. Safety
Tools should have safeguards to prevent dangerous operations.

### 4. Idempotency
Tools should be safe to run multiple times.

## Example Tool

```python
def read_file_tool(filename: str) -> str:
    """
    Reads a file and returns its contents.
    
    Args:
        filename: Path to the file to read
    
    Returns:
        File contents as string
    """
    try:
        with open(filename, 'r') as f:
            return f.read()
    except FileNotFoundError:
        return f"Error: File '{filename}' not found"
    except Exception as e:
        return f"Error: {str(e)}"
```

## Registering Tools

```python
agent.register_tool(
    Tool(
        name="read_file",
        description="Reads a file from the filesystem",
        function=read_file_tool
    )
)
```

## Best Practices

1. **Limit tool access**: Only give agents tools they need
2. **Validate inputs**: Check inputs before executing
3. **Log tool usage**: Track what tools agents use
4. **Rate limiting**: Prevent abuse
5. **Sandboxing**: Isolate tool execution
