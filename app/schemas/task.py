import datetime
from typing import Optional

from pydantic import BaseModel, Field


class TaskBase(BaseModel):
    title: str = Field(..., min_length=5, max_length=100,
                       description="The title of the task")
    description: str = Field(
        None,
        max_length=1000,
        description="Detailed description of the task"
    )

    status: str = Field(
        default="pending", description="Task status: pending, in_progress, completed"
    )

    priority: int = Field(
        default=3,
        ge=1,
        le=5,
        description="Task priority(1-5), where 5 is highest"
    )

class TaskCreate(TaskBase):
    assigned_to: int = Field(None,gt=0,description="The id of the assigned user")


class TaskUpdate(BaseModel):
    title: str = Field(..., min_length=5, max_length=100,)
    description: str = Field(
        None,
        max_length=1000,
        description="Detailed description of the task"
    )
    status: str = Field(
        default="pending", description="Task status: pending, in_progress, completed"
    )

    priority: int = Field(
        default=3,
        ge=1,
        le=5,
        description="Task priority(1-5), where 5 is highest"
    )

class TaskResponse(TaskBase):
    id: int
    created_by: int
    assigned_to: Optional[int] = None
    created_at: datetime
    completed_at: Optional[datetime] = None
    updated_at: datetime

    class Config:
        from_attributes = True