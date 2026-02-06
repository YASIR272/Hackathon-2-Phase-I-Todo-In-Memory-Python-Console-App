#!/usr/bin/env python3
"""
Script to run the CLI-based todo application.

This script properly configures the Python path to allow importing modules from the src directory.
"""

import sys
import os

# Add the src directory to the Python path
src_dir = os.path.join(os.path.dirname(__file__), 'src')
sys.path.insert(0, src_dir)

# Import and run the main function from the todo_app
from todo_app.main import main

if __name__ == "__main__":
    main()