from pydantic import BaseModel
from typing import Literal

class Task(BaseModel):
    task_id: int
    title: str
    description: str
    status: Literal["pending", "in_progress", "completed"]

class TaskStatus(BaseModel):
    status: Literal["pending", "in_progress", "completed"]