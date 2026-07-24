"""Tool management and execution."""

from typing import Any, Dict, List, Optional, Callable
from pydantic import BaseModel
from abc import ABC, abstractmethod
import inspect
import logging

logger = logging.getLogger(__name__)


class ToolSchema(BaseModel):
    """Schema for a tool."""
    name: str
    description: str
    parameters: Dict[str, Any]
    returns: str


class Tool(ABC):
    """Base class for tools."""
    
    def __init__(self, name: str, description: str = ""):
        self.name = name
        self.description = description
    
    @abstractmethod
    def __call__(self, *args, **kwargs) -> Any:
        """Execute the tool."""
        pass
    
    def get_schema(self) -> ToolSchema:
        """Get tool schema."""
        sig = inspect.signature(self.__call__)
        parameters = {}
        for param_name, param in sig.parameters.items():
            if param_name != "self":
                parameters[param_name] = {
                    "type": str(param.annotation),
                    "required": param.default == inspect.Parameter.empty,
                }
        
        return ToolSchema(
            name=self.name,
            description=self.description,
            parameters=parameters,
            returns=str(sig.return_annotation),
        )


class ToolRegistry:
    """Registry for managing tools."""
    
    def __init__(self):
        self.tools: Dict[str, Tool] = {}
    
    def register(self, tool: Tool) -> None:
        """Register a tool."""
        self.tools[tool.name] = tool
        logger.info(f"Tool '{tool.name}' registered")
    
    def unregister(self, tool_name: str) -> None:
        """Unregister a tool."""
        if tool_name in self.tools:
            del self.tools[tool_name]
            logger.info(f"Tool '{tool_name}' unregistered")
    
    def get(self, tool_name: str) -> Optional[Tool]:
        """Get a tool by name."""
        return self.tools.get(tool_name)
    
    def list_tools(self) -> List[str]:
        """List all registered tools."""
        return list(self.tools.keys())
    
    def get_schemas(self) -> List[ToolSchema]:
        """Get schemas for all tools."""
        return [tool.get_schema() for tool in self.tools.values()]
    
    def execute(
        self,
        tool_name: str,
        *args,
        **kwargs,
    ) -> Any:
        """Execute a tool."""
        tool = self.get(tool_name)
        if not tool:
            raise ValueError(f"Tool '{tool_name}' not found")
        
        try:
            result = tool(*args, **kwargs)
            logger.info(f"Tool '{tool_name}' executed successfully")
            return result
        except Exception as e:
            logger.error(f"Error executing tool '{tool_name}': {e}")
            raise