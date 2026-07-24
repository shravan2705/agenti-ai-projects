"""Core Agent class and orchestration."""

from typing import Any, Dict, List, Optional, Callable
from pydantic import BaseModel, Field
from abc import ABC, abstractmethod
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class AgentConfig(BaseModel):
    """Configuration for an agent."""
    name: str
    description: str = ""
    max_iterations: int = 10
    timeout: int = 300
    debug: bool = False


class Agent(ABC):
    """Base class for autonomous agents."""
    
    def __init__(
        self,
        config: AgentConfig,
        tools: Optional[List[Any]] = None,
        memory: Optional[Any] = None,
        llm: Optional[Any] = None,
    ):
        self.config = config
        self.tools = tools or []
        self.memory = memory
        self.llm = llm
        self.execution_history = []
        
    @abstractmethod
    def run(self, task: str, **kwargs) -> str:
        """Execute a task."""
        pass
    
    @abstractmethod
    def think(self, context: str) -> str:
        """Reason about a task."""
        pass
    
    def add_tool(self, tool: Any) -> None:
        """Register a tool."""
        self.tools.append(tool)
        logger.info(f"Tool {tool.name} registered with {self.config.name}")
    
    def get_status(self) -> Dict[str, Any]:
        """Get agent status."""
        return {
            "name": self.config.name,
            "status": "ready",
            "tools_count": len(self.tools),
            "iterations": len(self.execution_history),
        }


class AgentTeam:
    """Manages a team of agents working together."""
    
    def __init__(self, agents: List[Agent], name: str = "AgentTeam"):
        self.agents = agents
        self.name = name
        self.collaboration_history = []
    
    def collaborate(
        self,
        task: str,
        coordinator: Optional[Agent] = None,
    ) -> Dict[str, Any]:
        """Coordinate multiple agents on a task."""
        logger.info(f"Team {self.name} collaborating on task: {task}")
        
        results = {}
        for agent in self.agents:
            try:
                result = agent.run(task)
                results[agent.config.name] = result
            except Exception as e:
                logger.error(f"Error running agent {agent.config.name}: {e}")
                results[agent.config.name] = f"Error: {str(e)}"
        
        self.collaboration_history.append({
            "task": task,
            "timestamp": datetime.now(),
            "results": results,
        })
        
        return results
    
    def get_summary(self) -> Dict[str, Any]:
        """Get team summary."""
        return {
            "name": self.name,
            "agent_count": len(self.agents),
            "agents": [a.config.name for a in self.agents],
            "collaborations": len(self.collaboration_history),
        }