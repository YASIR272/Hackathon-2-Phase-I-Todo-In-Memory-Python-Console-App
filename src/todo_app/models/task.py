"""
Task model for the console todo application.

Represents a single todo item in the application with id, title, description, and completion status.
"""

from typing import Optional


class Task:
    """
    Represents a single todo item in the application.

    Attributes:
        id (int): Unique identifier, auto-generated
        title (str): Required, non-empty
        description (str): Optional, can be empty
        completed (bool): Default is False
    """

    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task (required, non-empty)
            description (str): Optional description of the task
            completed (bool): Completion status, default False
        """
        self.id = task_id
        self.title = self._validate_title(title)
        self.description = description
        self.completed = completed

    def _validate_title(self, title: str) -> str:
        """
        Validate that the title is provided and non-empty.

        Args:
            title (str): Title to validate

        Returns:
            str: Validated title

        Raises:
            ValueError: If title is empty
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")
        return title.strip()

    def __repr__(self) -> str:
        """Return string representation of the task."""
        status = "✓" if self.completed else "○"
        return f"Task(id={self.id}, title='{self.title}', completed={self.completed})"

    def to_dict(self) -> dict:
        """
        Convert task to dictionary representation.

        Returns:
            dict: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }