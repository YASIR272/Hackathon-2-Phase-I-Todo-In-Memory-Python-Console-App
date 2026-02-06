# Quickstart Guide: Console Todo Application

## Prerequisites
- Python 3.13+ installed on your system
- Terminal/command prompt access

## Setup
1. Clone or download the project repository
2. Navigate to the project root directory
3. Ensure you have Python 3.13+ installed (`python --version`)

## Running the Application
1. From the project root directory, run:
   ```bash
   python src/todo_app/main.py
   ```
2. The application will start and display the main menu
3. Follow the on-screen prompts to interact with the application

## Basic Usage
- **Add Task**: Select option 1, enter a title (and optional description)
- **View Tasks**: Select option 2 to see all tasks with their status
- **Update Task**: Select option 3, enter task ID and new details
- **Delete Task**: Select option 4, enter task ID to remove
- **Toggle Completion**: Select option 5, enter task ID to mark complete/incomplete
- **Exit**: Select option 6 to quit the application

## Expected Behavior
- The application will run in an infinite loop until the user chooses to exit
- All data is stored in memory only and will be lost when the application closes
- Error messages will be displayed for invalid inputs
- The menu will refresh after each operation