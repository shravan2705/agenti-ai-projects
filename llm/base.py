"""Base LLM interface."""

from typing import Any, Dict, List, Optional
from pydantic import BaseModel
from abc import ABC, abstractmethod


class Message(BaseModel):
    """A single message."""
    role: str  # user, assistant, system
    content: str


class LLMResponse(BaseModel):
    """Response from an LLM."""
    content: str
    model: str
    stop_reason: str
    usage: Dict[str, int] = {}


class BaseLLM(ABC):
    """Base class for LLM integrations."""
    
    @abstractmethod
    def generate(
        self,
        messages: List[Message],
        **kwargs,
    ) -> LLMResponse:
        """Generate a response."""
        pass
    
    @abstractmethod
    def stream(
        self,
        messages: List[Message],
        **kwargs,
    ):
        """Stream a response."""
        pass