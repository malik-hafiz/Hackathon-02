"""
Main entry point for the Todo Console Application.
Implements the CLI interface for interacting with the todo list.
"""
import sys
import os
# Add the src directory to the path so imports work correctly
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from todo import TodoList
from utils import format_task_status, get_short_id


def print_help():
    """
    Print the help message showing all available commands.
    """
    print("\n--- TODO APP HELP ---")
    print("Available commands:")
    print("  add <title> [description]    - Add a new task")
    print("  delete <task_id>             - Delete a task by ID")
    print("  update <task_id> [title] [description] - Update a task")
    print("  view                         - View all tasks")
    print("  toggle <task_id>             - Toggle task completion status")
    print("  help                         - Show this help message")
    print("  exit                         - Exit the application")
    print("---------------------\n")


def print_tasks(todo_list):
    """
    Print all tasks in a formatted way.
    
    Args:
        todo_list (TodoList): The todo list to display
    """
    if len(todo_list) == 0:
        print("\nNo tasks found. Add some tasks to get started!")
        return
    
    print("\n--- YOUR TASKS ---")
    for task in todo_list.get_all_tasks():
        status = format_task_status(task.completed)
        short_id = get_short_id(task.id)
        print(f"{status} [{short_id}] {task.title}")
        if task.description:
            print(f"    Description: {task.description}")
    print("------------------\n")


def main():
    """
    Main function that runs the CLI loop for the todo application.
    """
    print("Welcome to the Todo Console Application!")
    print("Type 'help' for available commands or 'exit' to quit.")
    
    todo_list = TodoList()
    
    while True:
        try:
            # Get user input and parse the command
            user_input = input("\ntodo> ").strip()
            if not user_input:
                continue
            
            parts = user_input.split()
            command = parts[0].lower()
            
            if command == "exit":
                print("Goodbye!")
                sys.exit(0)
            
            elif command == "help":
                print_help()
            
            elif command == "add":
                if len(parts) < 2:
                    print("Usage: add <title> [description]")
                    continue
                
                title = parts[1]
                description = " ".join(parts[2:]) if len(parts) > 2 else ""
                
                task = todo_list.add_task(title, description)
                short_id = get_short_id(task.id)
                print(f"Added task: [{short_id}] {title}")
            
            elif command == "delete":
                if len(parts) != 2:
                    print("Usage: delete <task_id>")
                    continue
                
                task_id = parts[1]
                if todo_list.delete_task(task_id):
                    print(f"Deleted task with ID: {task_id}")
                else:
                    print(f"Task with ID {task_id} not found")
            
            elif command == "update":
                if len(parts) < 3:
                    print("Usage: update <task_id> [title] [description]")
                    continue
                
                task_id = parts[1]
                title = parts[2] if len(parts) > 2 else None
                description = " ".join(parts[3:]) if len(parts) > 3 else None
                
                # If only task_id is provided, don't update anything
                if title is None and description is None:
                    print("Usage: update <task_id> [title] [description]")
                    continue
                
                if todo_list.update_task(task_id, title, description):
                    print(f"Updated task with ID: {task_id}")
                else:
                    print(f"Task with ID {task_id} not found")
            
            elif command == "view":
                print_tasks(todo_list)
            
            elif command == "toggle":
                if len(parts) != 2:
                    print("Usage: toggle <task_id>")
                    continue
                
                task_id = parts[1]
                if todo_list.toggle_task(task_id):
                    task = todo_list.get_task(task_id)
                    status = "completed" if task.completed else "incomplete"
                    print(f"Toggled task {task_id} as {status}")
                else:
                    print(f"Task with ID {task_id} not found")
            
            else:
                print(f"Unknown command: {command}. Type 'help' for available commands.")
        
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            sys.exit(0)
        except EOFError:
            print("\n\nGoodbye!")
            sys.exit(0)


if __name__ == "__main__":
    main()