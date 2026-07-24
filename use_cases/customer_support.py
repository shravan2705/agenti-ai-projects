"""Customer Support Agent - Intelligent customer service."""

from typing import Optional, Dict, Any
from enum import Enum
from core.agent import Agent, AgentConfig
from core.memory import ConversationMemory
from core.tools import Tool


class TicketPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class TicketClassificationTool(Tool):
    """Ticket classification tool."""
    
    def __init__(self):
        super().__init__(
            name="classify_ticket",
            description="Classifies support tickets"
        )
    
    def __call__(self, issue: str) -> Dict[str, Any]:
        return {
            "category": "technical",
            "priority": "high",
            "recommended_team": "tier1_support",
        }


class KnowledgeBaseTool(Tool):
    """Knowledge base search tool."""
    
    def __init__(self):
        super().__init__(
            name="search_kb",
            description="Searches knowledge base for solutions"
        )
    
    def __call__(self, query: str, num_results: int = 5) -> list:
        return [
            {"article_id": 1, "relevance": 0.95, "title": "Article 1"},
        ]


class SupportAgent(Agent):
    """Agent for customer support."""
    
    def __init__(self):
        config = AgentConfig(
            name="SupportAgent",
            description="Provides intelligent customer support",
        )
        super().__init__(
            config=config,
            tools=[
                TicketClassificationTool(),
                KnowledgeBaseTool(),
            ],
            memory=ConversationMemory(),
        )
    
    def handle_ticket(
        self,
        issue: str,
        priority: str = "medium",
    ) -> str:
        """Handle a support ticket."""
        self.memory.add_message("user", issue)
        response = f"Ticket handling: {issue} (Priority: {priority})"
        self.memory.add_message("assistant", response)
        return response
    
    def run(self, task: str, **kwargs) -> str:
        return self.handle_ticket(task)
    
    def think(self, context: str) -> str:
        return f"Routing support request: {context}"