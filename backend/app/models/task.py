"""Task model for todo items with user isolation.

This module defines the Task SQLModel with user_id foreign key.
"""

from sqlmodel import SQLModel, Field
from datetime import datetime


class Task(SQLModel, table=True):
    """Task model representing a todo item.

    Each task belongs to exactly one user, enforcing user isolation.
    Tasks can be created, updated, toggled, and deleted.
    """

    __tablename__: str = "tasks"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", index=True)
    title: str = Field(max_length=200, min_length=1)
    description: str | None = Field(default=None, max_length=2000)
    is_completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    def __repr__(self) -> str:
        return f"Task(id={self.id}, user_id={self.user_id}, title={self.title[:30] if self.title else ''}...)"
