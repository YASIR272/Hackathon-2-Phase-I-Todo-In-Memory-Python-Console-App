# Data Model: Console Todo Application

## Entity: Task

**Description**: Represents a single todo item in the application

**Fields**:
- `id`: integer (unique identifier, auto-generated)
- `title`: string (required, non-empty)
- `description`: string (optional, can be empty)
- `completed`: boolean (default: False)

**Validation Rules**:
- ID must be unique across all tasks
- Title must be provided and non-empty
- ID must be positive integer
- Completed field must be boolean

**State Transitions**:
- Default state: `completed = False`
- State can transition from `False` to `True` (incomplete → complete)
- State can transition from `True` to `False` (complete → incomplete)

## Entity: TaskCollection

**Description**: Container for managing multiple tasks in memory

**Fields**:
- `tasks`: dictionary mapping ID (int) to Task objects
- `next_id`: integer (counter for generating next available ID)

**Operations**:
- Add task: Creates new task with auto-generated ID
- Get task by ID: Retrieve task by its unique ID
- Update task: Modify existing task properties
- Delete task: Remove task by its ID
- List all tasks: Return all tasks in the collection
- Toggle completion: Switch completed status of a task

**Validation Rules**:
- Task ID must exist before update/delete operations
- Task ID must be positive integer
- Operations must not result in duplicate IDs