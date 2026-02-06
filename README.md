# CLI Todo Application

A simple, in-memory command-line interface (CLI) todo application built with Python. This application allows users to manage their tasks directly from the terminal without any external dependencies.

## Features

- Add new tasks with titles and descriptions
- View all tasks with completion status
- Update existing tasks
- Delete tasks
- Toggle task completion status
- In-memory storage (no database required)
- Clean and intuitive console interface

## Prerequisites

- Python 3.13 or higher

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. The application uses only built-in Python libraries, so no additional installation is required.

## Usage

Run the application using the following command:

```bash
python run_todo_app.py
```

The application will start and present you with a menu of options:
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Toggle Task Completion
6. Exit

Follow the on-screen prompts to manage your tasks.

## Project Structure

```
├── run_todo_app.py          # Entry point to run the application
├── requirements.txt         # Lists project dependencies (none required)
├── README.md              # This file
├── CLAUDE.md              # Claude Code Rules
├── .claude/               # Claude configuration files
├── .specify/              # Specification kit files
├── history/               # Prompt history records
├── specs/                 # Project specifications
└── src/
    └── todo_app/
        ├── __init__.py
        ├── main.py                    # Main application entry point
        ├── models/
        │   ├── __init__.py
        │   └── task.py               # Task model definition
        ├── services/
        │   ├── __init__.py
        │   └── task_manager.py       # Task management service
        └── cli/
            ├── __init__.py
            └── console_interface.py  # Console user interface
```

## How It Works

The application follows a clean architecture pattern:

- **Models**: Define the data structures (Task model)
- **Services**: Handle business logic (TaskManager service)
- **CLI**: Handle user interaction (ConsoleInterface)

All data is stored in-memory, meaning tasks will be lost when the application exits. This makes it ideal for quick task management without persistence requirements.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

- Built using Spec-Driven Development (SDD) methodology
- Follows clean architecture principles
- Uses only Python built-in libraries for minimal dependencies