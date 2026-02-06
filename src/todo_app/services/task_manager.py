"""
TaskManager service for the console todo application.

Implements CRUD operations for tasks with in-memory storage.
"""

from typing import Dict, List, Optional
from ..models.task import Task


class TaskManager:
    """
    TaskManager service class that stores tasks in memory and implements CRUD operations.
    """

    def __init__(self):
        """
        Initialize the TaskManager with empty task storage and ID counter.
        """
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> int:
        """
        Create a new task with auto-generated unique ID and set default status to incomplete.

        Args:
            title (str): Title of the task (required, non-empty)
            description (str): Optional description of the task

        Returns:
            int: Unique task ID assigned to the new task

        Raises:
            ValueError: If title is empty
        """
        task_id = self._next_id
        new_task = Task(task_id=task_id, title=title, description=description, completed=False)
        self._tasks[task_id] = new_task
        self._next_id += 1
        return task_id

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Retrieve task by its unique ID.

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            Task: The task with the specified ID

        Raises:
            KeyError: If task ID doesn't exist
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")
        return self._tasks[task_id]

    def get_all_tasks(self) -> List[Task]:
        """
        Return all tasks in the system with their complete details.

        Returns:
            List[Task]: List of all tasks
        """
        return list(self._tasks.values())

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update the specified fields of an existing task.

        Args:
            task_id (int): ID of the task to update
            title (Optional[str]): New title (optional)
            description (Optional[str]): New description (optional)

        Returns:
            bool: True if update was successful

        Raises:
            KeyError: If task ID doesn't exist
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")

        task = self._tasks[task_id]

        if title is not None:
            task.title = task._validate_title(title)

        if description is not None:
            task.description = description

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Remove the task from the system.

        Args:
            task_id (int): ID of the task to remove

        Returns:
            bool: True if deletion was successful

        Raises:
            KeyError: If task ID doesn't exist
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")

        del self._tasks[task_id]
        return True

    def toggle_completion(self, task_id: int) -> bool:
        """
        Switch the completion status of the task.

        Args:
            task_id (int): ID of the task to toggle

        Returns:
            bool: True if toggle was successful

        Raises:
            KeyError: If task ID doesn't exist
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")

        task = self._tasks[task_id]
        task.completed = not task.completed
        return True

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            int: The next available ID
        """
        return self._next_id