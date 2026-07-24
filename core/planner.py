"""Planning and task decomposition."""

from typing import Any, Dict, List, Optional
from pydantic import BaseModel
from enum import Enum
from datetime import datetime


class StepStatus(str, Enum):
    """Status of a planning step."""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"


class Step(BaseModel):
    """A single step in a plan."""
    id: str
    description: str
    dependencies: List[str] = []
    status: StepStatus = StepStatus.PENDING
    result: Optional[str] = None
    timestamp: datetime = None
    
    def __init__(self, **data):
        super().__init__(**data)
        if self.timestamp is None:
            self.timestamp = datetime.now()


class Plan(BaseModel):
    """A plan composed of multiple steps."""
    id: str
    goal: str
    steps: List[Step] = []
    status: StepStatus = StepStatus.PENDING
    created_at: datetime = None
    completed_at: Optional[datetime] = None
    
    def __init__(self, **data):
        super().__init__(**data)
        if self.created_at is None:
            self.created_at = datetime.now()


class Planner:
    """Decomposes tasks into executable steps."""
    
    def __init__(self):
        self.plans: Dict[str, Plan] = {}
    
    def create_plan(
        self,
        goal: str,
        steps_description: List[str],
    ) -> Plan:
        """Create a plan for a goal."""
        plan_id = f"plan_{len(self.plans)}"
        
        steps = []
        for i, desc in enumerate(steps_description):
            step = Step(
                id=f"step_{i}",
                description=desc,
                dependencies=[] if i == 0 else [f"step_{i-1}"],
            )
            steps.append(step)
        
        plan = Plan(
            id=plan_id,
            goal=goal,
            steps=steps,
        )
        
        self.plans[plan_id] = plan
        return plan
    
    def execute_step(self, plan_id: str, step_id: str, result: str) -> None:
        """Mark a step as completed."""
        if plan_id in self.plans:
            plan = self.plans[plan_id]
            for step in plan.steps:
                if step.id == step_id:
                    step.status = StepStatus.COMPLETED
                    step.result = result
                    break
    
    def get_next_step(self, plan_id: str) -> Optional[Step]:
        """Get the next executable step."""
        if plan_id not in self.plans:
            return None
        
        plan = self.plans[plan_id]
        for step in plan.steps:
            if step.status == StepStatus.PENDING:
                return step
        return None
    
    def is_plan_complete(self, plan_id: str) -> bool:
        """Check if plan is complete."""
        if plan_id not in self.plans:
            return False
        
        plan = self.plans[plan_id]
        return all(s.status == StepStatus.COMPLETED for s in plan.steps)