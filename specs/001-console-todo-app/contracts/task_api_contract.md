# Task API Contract: Console Todo Application

## Overview
This contract defines the expected behavior of the task management functions for the console todo application. Although this is a console application, these represent the internal function interfaces that will be implemented.

## Core Operations

### Add Task
**Function**: `add_task(title: str, description: str = "") -> int`
- **Input**: Task title (required), description (optional)
- **Output**: Unique task ID (integer)
- **Behavior**: Creates a new task with provided details, sets completion status to False, assigns unique ID
- **Validation**: Title must not be empty
- **Errors**: Raises ValueError if title is empty

### Get All Tasks
**Function**: `get_all_tasks() -> List[dict]`
- **Input**: None
- **Output**: List of task dictionaries with all task details
- **Behavior**: Returns all tasks in the system with their complete details
- **Validation**: None
- **Errors**: None

### Get Task by ID
**Function**: `get_task_by_id(task_id: int) -> dict`
- **Input**: Task ID (integer)
- **Output**: Task dictionary with details
- **Behavior**: Returns the task with the specified ID
- **Validation**: Task ID must exist in the system
- **Errors**: Raises KeyError if task ID doesn't exist

### Update Task
**Function**: `update_task(task_id: int, title: str = None, description: str = None) -> bool`
- **Input**: Task ID (required), new title (optional), new description (optional)
- **Output**: Boolean indicating success
- **Behavior**: Updates the specified fields of an existing task
- **Validation**: Task ID must exist in the system
- **Errors**: Raises KeyError if task ID doesn't exist

### Delete Task
**Function**: `delete_task(task_id: int) -> bool`
- **Input**: Task ID (integer)
- **Output**: Boolean indicating success
- **Behavior**: Removes the task from the system
- **Validation**: Task ID must exist in the system
- **Errors**: Raises KeyError if task ID doesn't exist

### Toggle Task Completion
**Function**: `toggle_completion(task_id: int) -> bool`
- **Input**: Task ID (integer)
- **Output**: Boolean indicating success
- **Behavior**: Switches the completion status of the task
- **Validation**: Task ID must exist in the system
- **Errors**: Raises KeyError if task ID doesn't exist