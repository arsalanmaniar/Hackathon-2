"""
Todo Console Application
Entry point for the Phase 1 Todo In-Memory Console App.
"""
# Task T003: Set up main.py as application entry point with basic structure
# Task T059: Add graceful exit handling in src/main.py
import sys


def main():
    """Main application entry point."""
    try:
        from .cli import TodoCLI
        app = TodoCLI()
        app.run()
    except KeyboardInterrupt:
        print("\nExiting application...")
        sys.exit(0)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    # When run as a script, we need to handle the import differently
    import os

    # Add the parent directory to sys.path to allow relative imports
    current_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(current_dir)
    if parent_dir not in sys.path:
        sys.path.insert(0, parent_dir)

    # Import after modifying the path
    from src.cli import TodoCLI
    main()