"""
Console interface for the todo application.

Provides the user interface for interacting with tasks through the console.
"""

from typing import Optional
from ..services.task_manager import TaskManager


class ConsoleInterface:
    """
    Console interface class that handles user input and output for the todo application.
    """

    def __init__(self, task_manager: TaskManager):
        """
        Initialize the console interface with a task manager.

        Args:
            task_manager (TaskManager): The task manager to use for operations
        """
        self.task_manager = task_manager

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*40)
        print("TODO APPLICATION")
        print("="*40)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Toggle Task Completion")
        print("6. Exit")
        print("-"*40)

    def get_user_choice(self) -> str:
        """
        Get user's menu choice.

        Returns:
            str: The user's choice
        """
        try:
            choice = input("Enter your choice (1-6): ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            print("\nExiting application...")
            return "6"  # Return exit choice

    def add_task(self):
        """Handle adding a new task."""
        print("\n--- Add New Task ---")
        try:
            title = input("Enter task title: ").strip()
            if not title:
                print("Error: Task title cannot be empty.")
                return

            description = input("Enter task description (optional, press Enter to skip): ").strip()
            description = description if description else ""

            task_id = self.task_manager.add_task(title, description)
            print(f"✓ Task added successfully with ID: {task_id}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def view_all_tasks(self):
        """Handle viewing all tasks."""
        print("\n--- All Tasks ---")
        tasks = self.task_manager.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        for task in tasks:
            status = "✓" if task.completed else "○"
            print(f"ID: {task.id} | [{status}] {task.title}")
            if task.description:
                print(f"     Description: {task.description}")
        print(f"\nTotal tasks: {len(tasks)}")

    def update_task(self):
        """Handle updating an existing task."""
        print("\n--- Update Task ---")
        try:
            task_id_input = input("Enter task ID to update: ").strip()
            if not task_id_input.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_input)
            task = self.task_manager.get_task_by_id(task_id)

            print(f"Current task: [{task.id}] {task.title}")
            if task.description:
                print(f"Current description: {task.description}")

            new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
            new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()

            # Use current values if user pressed Enter
            updated_title = new_title if new_title else None
            updated_description = new_description if new_description else None

            # If user entered the same as current, set to None to keep original
            if new_title == task.title:
                updated_title = None
            if new_description == task.description:
                updated_description = None

            self.task_manager.update_task(task_id, updated_title, updated_description)
            print(f"✓ Task {task_id} updated successfully.")
        except ValueError:
            print("Error: Task ID must be a number.")
        except KeyError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def delete_task(self):
        """Handle deleting a task."""
        print("\n--- Delete Task ---")
        try:
            task_id_input = input("Enter task ID to delete: ").strip()
            if not task_id_input.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_input)
            self.task_manager.delete_task(task_id)
            print(f"✓ Task {task_id} deleted successfully.")
        except ValueError:
            print("Error: Task ID must be a number.")
        except KeyError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def toggle_task_completion(self):
        """Handle toggling task completion status."""
        print("\n--- Toggle Task Completion ---")
        try:
            task_id_input = input("Enter task ID to toggle: ").strip()
            if not task_id_input.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_input)
            self.task_manager.toggle_completion(task_id)
            task = self.task_manager.get_task_by_id(task_id)
            status = "completed" if task.completed else "incomplete"
            print(f"✓ Task {task_id} marked as {status}.")
        except ValueError:
            print("Error: Task ID must be a number.")
        except KeyError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Application!")
        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_all_tasks()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.toggle_task_completion()
            elif choice == "6":
                print("Thank you for using the Todo Application. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")