"""Example of a multi-agent system."""

from core.agent import Agent, AgentTeam, AgentConfig
from core.memory import ConversationMemory
from core.tools import Tool


class DataAnalyzerAgent(Agent):
    """Agent specialized in data analysis."""
    
    def __init__(self):
        config = AgentConfig(
            name="DataAnalyzer",
            description="Analyzes data and generates insights",
        )
        super().__init__(config, memory=ConversationMemory())
    
    def run(self, task: str, **kwargs) -> str:
        return f"DataAnalyzer: Analyzed {task}"
    
    def think(self, context: str) -> str:
        return f"Analyzing data from context: {context}"


class ReportWriterAgent(Agent):
    """Agent specialized in report writing."""
    
    def __init__(self):
        config = AgentConfig(
            name="ReportWriter",
            description="Writes comprehensive reports",
        )
        super().__init__(config, memory=ConversationMemory())
    
    def run(self, task: str, **kwargs) -> str:
        return f"ReportWriter: Generated report for {task}"
    
    def think(self, context: str) -> str:
        return f"Structuring report based on: {context}"


if __name__ == "__main__":
    # Create agents
    analyzer = DataAnalyzerAgent()
    writer = ReportWriterAgent()
    
    # Create team
    team = AgentTeam(
        agents=[analyzer, writer],
        name="AnalysisTeam"
    )
    
    # Collaborate
    task = "Analyze quarterly sales and generate report"
    results = team.collaborate(task=task)
    
    print(f"Team: {team.name}")
    print(f"Task: {task}\n")
    for agent_name, result in results.items():
        print(f"{agent_name}: {result}")
    
    # Show team summary
    print(f"\nTeam Summary:")
    print(team.get_summary())