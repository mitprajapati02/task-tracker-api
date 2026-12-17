from typing import Literal

from pydantic import BaseModel


class Task(BaseModel):
    task_id: int
    title: str
    description: str
    status: Literal["pending", "in_progress", "completed"] = "pending"

