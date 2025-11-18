from pydantic import BaseModel
from enum import Enum

class StatusEnum(str, Enum):
    todo = "todo"
    inProgress = "inProgress"
    done = "done"

class TaskBase(BaseModel):
    title: str
    description: str
    status: StatusEnum = StatusEnum.todo

class TaskCreate(TaskBase):
    pass

class Task(TaskBase):
    id: int
    class Config:
        orm_mode = True
