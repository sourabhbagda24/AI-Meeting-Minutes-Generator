from typing import List
from pydantic import BaseModel


class SummaryOutput(BaseModel):
    summary: str
    discussion_points: List[str]


class DecisionOutput(BaseModel):
    decisions: List[str]


class ActionItem(BaseModel):
    owner: str
    task: str
    priority: str
    status: str = "Pending"


class ActionItemOutput(BaseModel):
    action_items: List[ActionItem]


class DeadlineItem(BaseModel):
    task: str
    owner: str
    deadline: str


class DeadlineOutput(BaseModel):
    deadlines: List[DeadlineItem]


class OutcomeOutput(BaseModel):
    outcomes: List[str]
    next_steps: List[str]
    risks: List[str]