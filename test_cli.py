#!/usr/bin/env python3
"""
Test script to verify the CLI functionality of the Todo Console Application.
"""
import sys
import os
from io import StringIO
from unittest.mock import patch

# Add the phase-1-todo directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'phase-1-todo'))

from src.cli import TodoCLI


def test_cli_functionality():
    """Test the CLI functionality by simulating user input."""
    print("Testing CLI functionality...")

    # Create a TodoCLI instance
    cli = TodoCLI()

    # Test adding a task
    print("1. Testing add_task via CLI...")
    with patch('builtins.input', side_effect=['Buy milk']):
        # Capture print output
        import io
        from contextlib import redirect_stdout
        f = io.StringIO()
        with redirect_stdout(f):
            cli.add_task()
        output = f.getvalue()
        print(f"   {output.strip()}")

    # Test viewing tasks
    print("2. Testing view_tasks via CLI...")
    f = io.StringIO()
    with redirect_stdout(f):
        cli.view_tasks()
    output = f.getvalue()
    print(f"   {output.strip()}")

    # Test updating a task
    print("3. Testing update_task via CLI...")
    with patch('builtins.input', side_effect=['1', 'Buy milk and bread']):
        f = io.StringIO()
        with redirect_stdout(f):
            cli.update_task()
        output = f.getvalue()
        print(f"   {output.strip()}")

    # Test toggling completion
    print("4. Testing toggle_complete via CLI...")
    with patch('builtins.input', side_effect=['1']):
        f = io.StringIO()
        with redirect_stdout(f):
            cli.toggle_complete()
        output = f.getvalue()
        print(f"   {output.strip()}")

    # Test deleting a task
    print("5. Testing delete_task via CLI...")
    with patch('builtins.input', side_effect=['1']):
        f = io.StringIO()
        with redirect_stdout(f):
            cli.delete_task()
        output = f.getvalue()
        print(f"   {output.strip()}")

    print("CLI functionality test completed!")


if __name__ == "__main__":
    test_cli_functionality()