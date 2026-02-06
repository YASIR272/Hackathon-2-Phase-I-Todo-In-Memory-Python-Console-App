#!/usr/bin/env python3
"""
Main entry point for the console todo application.

This module initializes the application components and starts the main loop.
"""

from todo_app.services.task_manager import TaskManager
from todo_app.cli.console_interface import ConsoleInterface


def main():
    """
    Main function to run the todo application.
    """
    # Instantiate TaskManager and ConsoleInterface
    task_manager = TaskManager()
    console_interface = ConsoleInterface(task_manager)

    # Start the main application loop
    console_interface.run()


if __name__ == "__main__":
    main()