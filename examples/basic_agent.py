"""Basic example of creating and using an agent."""

from core.agent import Agent, AgentConfig
from core.memory import ConversationMemory
from core.tools import Tool
from core.planner import Planner
import logging

logging.basicConfig(level=logging.INFO)


class CalculatorTool(Tool):
    """Simple calculator tool."""
    
    def __init__(self):
        super().__init__(
            name="calculator",
            description="Performs basic mathematical operations"
        )
    
    def __call__(self, expression: str) -> float:
        """Evaluate a mathematical expression."""
        try:
            result = eval(expression)
            return result
        except Exception as e:
            return f"Error: {str(e)}"


class SimpleAgent(Agent):
    """A simple agent implementation."""
    
    def __init__(self, config: AgentConfig):
        super().__init__(
            config=config,
            tools=[CalculatorTool()],
            memory=ConversationMemory(),
        )
        self.planner = Planner()
    
    def run(self, task: str, **kwargs) -> str:
        """Execute a task."""
        self.memory.add_message("user", task)
        
        # Think about the task
        thought = self.think(task)
        self.memory.add_message("assistant", thought)
        
        # Create a plan
        plan = self.planner.create_plan(
            goal=task,
            steps_description=[
                "Parse the task",
                "Execute the calculation",
                "Format the result",
            ],
        )
        
        # Execute plan (simplified)
        response = f"Executed: {task}\nThought: {thought}"
        
        self.execution_history.append({
            "task": task,
            "response": response,
        })
        
        return response
    
    def think(self, context: str) -> str:
        """Reason about a task."""
        return f"Thinking about: {context}..."


if __name__ == "__main__":
    # Create agent
    config = AgentConfig(
        name="BasicAgent",
        description="A basic demonstration agent",
        max_iterations=5,
    )
    
    agent = SimpleAgent(config)
    
    # Run some tasks
    tasks = [
        "What is 10 + 5?",
        "Calculate 20 * 3",
        "Solve 100 / 4",
    ]
    
    for task in tasks:
        result = agent.run(task)
        print(f"Task: {task}")
        print(f"Result: {result}\n")
    
    # Show status
    print("Agent Status:")
    print(agent.get_status())