from pydantic import BaseModel
from typing import List, Optional

class ActionItemSchema(BaseModel):
    task: str
    assignee: Optional[str] = None
    deadline: Optional[str] = None

class SummarySchema(BaseModel):
    decisions: List[str]
    action_items: List[ActionItemSchema]
    discussion_points: List[str]
    next_steps: List[str]

class MeetingResponse(BaseModel):
    status: str
    file_id: str
    transcript: str
    short_summary: str
    summary: SummarySchema