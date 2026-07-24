"""Memory management for agents."""

from typing import Any, Dict, List, Optional
from pydantic import BaseModel
from datetime import datetime
from collections import deque
import json


class MemoryEntry(BaseModel):
    """A single memory entry."""
    key: str
    value: Any
    timestamp: datetime = None
    tags: List[str] = []
    
    def __init__(self, **data):
        super().__init__(**data)
        if self.timestamp is None:
            self.timestamp = datetime.now()


class Memory:
    """Base class for memory systems."""
    
    def __init__(self, max_size: int = 1000):
        self.max_size = max_size
        self.store = {}
    
    def add(self, key: str, value: Any, tags: List[str] = None) -> None:
        """Add to memory."""
        entry = MemoryEntry(
            key=key,
            value=value,
            tags=tags or []
        )
        self.store[key] = entry
    
    def retrieve(self, key: str) -> Optional[Any]:
        """Retrieve from memory."""
        if key in self.store:
            return self.store[key].value
        return None
    
    def search(self, query: str) -> List[Dict[str, Any]]:
        """Search memory."""
        results = []
        for key, entry in self.store.items():
            if query.lower() in key.lower() or any(
                query.lower() in tag.lower() for tag in entry.tags
            ):
                results.append({
                    "key": key,
                    "value": entry.value,
                    "timestamp": entry.timestamp,
                })
        return results
    
    def clear(self) -> None:
        """Clear memory."""
        self.store.clear()


class ConversationMemory(Memory):
    """Memory specifically for conversation history."""
    
    def __init__(self, max_size: int = 100):
        super().__init__(max_size)
        self.messages = deque(maxlen=max_size)
    
    def add_message(
        self,
        role: str,
        content: str,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Add a message to conversation history."""
        message = {
            "role": role,
            "content": content,
            "timestamp": datetime.now(),
            "metadata": metadata or {},
        }
        self.messages.append(message)
    
    def get_history(self) -> List[Dict[str, Any]]:
        """Get conversation history."""
        return list(self.messages)
    
    def get_context(self, window_size: int = 5) -> str:
        """Get recent context for LLM input."""
        recent = list(self.messages)[-window_size:]
        context = ""
        for msg in recent:
            context += f"{msg['role'].upper()}: {msg['content']}\n"
        return context
    
    def summarize(self) -> str:
        """Summarize conversation (placeholder)."""
        return f"Conversation with {len(self.messages)} messages"