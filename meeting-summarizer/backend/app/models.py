from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class ActionItem(BaseModel):
    task: str
    assignee: Optional[str] = None
    deadline: Optional[str] = None

class MeetingSummary(BaseModel):
    decisions: List[str] = []
    action_items: List[ActionItem] = []
    discussion_points: List[str] = []
    next_steps: List[str] = []

class ProcessedMeeting(BaseModel):
    id: str
    filename: str
    transcript: str
    short_summary: str
    summary: MeetingSummary
    created_at: datetime

class UploadResponse(BaseModel):
    status: str
    file_id: str
    transcript: str
    short_summary: str
    summary: MeetingSummary