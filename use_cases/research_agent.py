"""Research Agent - Gathers and synthesizes information."""

from typing import Optional, Dict, Any
from core.agent import Agent, AgentConfig
from core.memory import ConversationMemory
from core.tools import Tool


class WebSearchTool(Tool):
    """Web search tool."""
    
    def __init__(self):
        super().__init__(
            name="web_search",
            description="Search the web for information"
        )
    
    def __call__(self, query: str, num_results: int = 5) -> Dict[str, Any]:
        return {
            "query": query,
            "results_count": num_results,
            "status": "success",
        }


class SummarizationTool(Tool):
    """Text summarization tool."""
    
    def __init__(self):
        super().__init__(
            name="summarize",
            description="Summarize text content"
        )
    
    def __call__(self, text: str) -> str:
        return f"Summary of {len(text)} characters of text"


class ResearchAgent(Agent):
    """Agent for conducting research."""
    
    def __init__(self):
        config = AgentConfig(
            name="ResearchAgent",
            description="Conducts comprehensive research on topics",
            max_iterations=15,
        )
        super().__init__(
            config=config,
            tools=[
                WebSearchTool(),
                SummarizationTool(),
            ],
            memory=ConversationMemory(),
        )
    
    def run(self, task: str, **kwargs) -> str:
        """Execute research task."""
        depth = kwargs.get("depth", "standard")
        self.memory.add_message("user", task)
        
        response = f"Researching: {task} (depth: {depth})"
        self.memory.add_message("assistant", response)
        
        return response
    
    def think(self, context: str) -> str:
        return f"Developing research strategy for: {context}"