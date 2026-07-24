"""Content Creator Agent - Multi-format content generation."""

from typing import Optional, Dict, Any
from enum import Enum
from core.agent import Agent, AgentConfig
from core.memory import ConversationMemory
from core.tools import Tool


class ContentType(str, Enum):
    BLOG_POST = "blog_post"
    SOCIAL_MEDIA = "social_media"
    EMAIL = "email"
    ARTICLE = "article"


class ContentGenerationTool(Tool):
    """Content generation tool."""
    
    def __init__(self):
        super().__init__(
            name="generate_content",
            description="Generates content in various formats"
        )
    
    def __call__(
        self,
        topic: str,
        content_type: str,
        tone: str = "professional",
    ) -> str:
        return f"Generated {content_type} about {topic} ({tone} tone)"


class SEOOptimizationTool(Tool):
    """SEO optimization tool."""
    
    def __init__(self):
        super().__init__(
            name="optimize_seo",
            description="Optimizes content for SEO"
        )
    
    def __call__(self, content: str, keywords: list) -> Dict[str, Any]:
        return {
            "seo_score": 85,
            "keywords_integrated": len(keywords),
            "recommendations": [],
        }


class ContentCreator(Agent):
    """Agent for content creation."""
    
    def __init__(self):
        config = AgentConfig(
            name="ContentCreator",
            description="Creates multi-format content",
        )
        super().__init__(
            config=config,
            tools=[
                ContentGenerationTool(),
                SEOOptimizationTool(),
            ],
            memory=ConversationMemory(),
        )
    
    def run(self, task: str, **kwargs) -> str:
        self.memory.add_message("user", task)
        response = f"Creating content for: {task}"
        self.memory.add_message("assistant", response)
        return response
    
    def think(self, context: str) -> str:
        return f"Planning content strategy for: {context}"