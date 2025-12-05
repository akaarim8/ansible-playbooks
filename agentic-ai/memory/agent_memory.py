#!/usr/bin/env python3
"""
Agent Memory System
Enables agents to remember past interactions and learn from them
"""

from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import json

class AgentMemory:
    """Memory system for AI agents"""
    
    def __init__(self, max_entries: int = 1000):
        """Initialize memory"""
        self.memory: List[Dict[str, Any]] = []
        self.max_entries = max_entries
        
    def store(self, content: str, metadata: Dict[str, Any] = None) -> str:
        """Store a memory entry"""
        entry = {
            'id': len(self.memory),
            'content': content,
            'metadata': metadata or {},
            'timestamp': datetime.now().isoformat(),
            'access_count': 0,
            'last_accessed': None
        }
        
        self.memory.append(entry)
        
        # Limit memory size
        if len(self.memory) > self.max_entries:
            self.memory.pop(0)
        
        return entry['id']
    
    def retrieve(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """Retrieve relevant memories based on query"""
        query_lower = query.lower()
        relevant = []
        
        for entry in self.memory:
            # Simple relevance check (in real system, use embeddings/similarity)
            if query_lower in entry['content'].lower():
                entry['access_count'] += 1
                entry['last_accessed'] = datetime.now().isoformat()
                relevant.append(entry)
        
        # Sort by relevance (access count + recency)
        relevant.sort(key=lambda x: (
            x['access_count'],
            datetime.fromisoformat(x['timestamp'])
        ), reverse=True)
        
        return relevant[:limit]
    
    def remember(self, key: str, value: Any) -> None:
        """Remember a key-value pair"""
        # Check if key already exists
        for entry in self.memory:
            if entry.get('key') == key:
                entry['value'] = value
                entry['updated_at'] = datetime.now().isoformat()
                return
        
        # Create new entry
        self.store(
            content=f"{key}: {value}",
            metadata={'key': key, 'value': value, 'type': 'key_value'}
        )
    
    def recall(self, key: str) -> Optional[Any]:
        """Recall a value by key"""
        for entry in self.memory:
            if entry.get('metadata', {}).get('key') == key:
                entry['access_count'] += 1
                entry['last_accessed'] = datetime.now().isoformat()
                return entry['metadata'].get('value')
        return None
    
    def forget_old(self, days: int = 30) -> int:
        """Forget memories older than specified days"""
        cutoff = datetime.now() - timedelta(days=days)
        initial_count = len(self.memory)
        
        self.memory = [
            entry for entry in self.memory
            if datetime.fromisoformat(entry['timestamp']) > cutoff
        ]
        
        forgotten = initial_count - len(self.memory)
        return forgotten
    
    def get_summary(self) -> Dict[str, Any]:
        """Get memory summary"""
        return {
            'total_entries': len(self.memory),
            'max_entries': self.max_entries,
            'oldest_entry': self.memory[0]['timestamp'] if self.memory else None,
            'newest_entry': self.memory[-1]['timestamp'] if self.memory else None,
            'most_accessed': max(
                self.memory,
                key=lambda x: x['access_count']
            ) if self.memory else None
        }

class AgentWithMemory:
    """An agent with memory capabilities"""
    
    def __init__(self, name: str):
        """Initialize agent with memory"""
        self.name = name
        self.memory = AgentMemory()
        
    def interact(self, user_input: str) -> str:
        """Interact with user, using memory"""
        # Store interaction
        self.memory.store(
            content=f"User: {user_input}",
            metadata={'type': 'interaction', 'role': 'user'}
        )
        
        # Check memory for relevant context
        relevant_memories = self.memory.retrieve(user_input, limit=3)
        
        # Generate response (simplified)
        if relevant_memories:
            context = "I remember: " + "; ".join([
                m['content'] for m in relevant_memories[:2]
            ])
            response = f"Based on our previous conversation, {context}. Here's my response to: {user_input}"
        else:
            response = f"Response to: {user_input}"
        
        # Store response
        self.memory.store(
            content=f"Agent: {response}",
            metadata={'type': 'interaction', 'role': 'agent'}
        )
        
        return response
    
    def remember_fact(self, fact: str, value: str):
        """Remember a fact"""
        self.memory.remember(fact, value)
        print(f"[{self.name}] Remembered: {fact} = {value}")
    
    def recall_fact(self, fact: str) -> Optional[str]:
        """Recall a fact"""
        value = self.memory.recall(fact)
        if value:
            print(f"[{self.name}] Recalled: {fact} = {value}")
        else:
            print(f"[{self.name}] Don't remember: {fact}")
        return value

def main():
    """Example of agent with memory"""
    print("=" * 60)
    print("Agent Memory System Example")
    print("=" * 60)
    
    # Create agent with memory
    agent = AgentWithMemory(name="MemoryBot")
    
    # Store some facts
    agent.remember_fact("user_name", "Alice")
    agent.remember_fact("favorite_color", "blue")
    agent.remember_fact("preferred_language", "Python")
    
    # Interact with memory
    print("\n" + "=" * 60)
    print("Interactions")
    print("=" * 60)
    
    interactions = [
        "Hello, what's my name?",
        "What programming language do I like?",
        "Tell me about Python",
        "What's my favorite color?"
    ]
    
    for user_input in interactions:
        print(f"\nUser: {user_input}")
        response = agent.interact(user_input)
        print(f"Agent: {response}")
    
    # Show memory summary
    print("\n" + "=" * 60)
    print("Memory Summary")
    print("=" * 60)
    summary = agent.memory.get_summary()
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
