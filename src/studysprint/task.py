"""Task model used by StudySprint."""

from dataclasses import dataclass
from datetime import date


@dataclass
class Task:
    """Represent one study task."""

    task_id: int
    title: str
    subject: str
    due_date: date | None = None
    completed: bool = False
