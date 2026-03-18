from typing import Optional

from sqlmodel import SQLModel


class TaskCreate(SQLModel):
    title: str
    completed: bool = False


class TaskRead(SQLModel):
    id: Optional[int] = None
    title: str
    completed: bool = False
