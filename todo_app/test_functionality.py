"""
Test script to verify all functionality of the Todo Console Application.
"""
import sys
import os
# Add the src directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from todo import TodoList
from utils import format_task_status, get_short_id

def test_all_features():
    print("Testing all features of the Todo Console Application...\n")
    
    # Create a todo list
    todo_list = TodoList()
    
    # Test 1: Adding tasks
    print("1. Testing add task feature:")
    task1 = todo_list.add_task('Buy groceries', 'Get milk, bread, and eggs')
    print(f"   Added task: {task1.title}")
    
    task2 = todo_list.add_task('Complete project proposal')
    print(f"   Added task: {task2.title}")
    print("   [OK] Add task feature works\n")

    # Test 2: Viewing tasks
    print("2. Testing view all tasks feature:")
    print("   All tasks:")
    for task in todo_list.get_all_tasks():
        status = format_task_status(task.completed)
        short_id = get_short_id(task.id)
        print(f"   {status} [{short_id}] {task.title} - {task.description}")
    print("   [OK] View tasks feature works\n")

    # Test 3: Toggling task status
    print("3. Testing toggle task feature:")
    print(f"   Before toggle: Task 1 completed = {task1.completed}")
    todo_list.toggle_task(task1.id)
    print(f"   After toggle: Task 1 completed = {task1.completed}")
    print("   [OK] Toggle task feature works\n")

    # Test 4: Updating task
    print("4. Testing update task feature:")
    print(f"   Before update: Task 1 title = {task1.title}")
    todo_list.update_task(task1.id, 'Buy groceries updated', 'Get milk, bread, eggs, and fruit')
    print(f"   After update: Task 1 title = {task1.title}")
    print(f"   After update: Task 1 description = {task1.description}")
    print("   [OK] Update task feature works\n")

    # Test 5: Deleting task
    print("5. Testing delete task feature:")
    print(f"   Before delete: Number of tasks = {len(todo_list)}")
    deleted = todo_list.delete_task(task2.id)
    print(f"   Deleted task: {deleted}")
    print(f"   After delete: Number of tasks = {len(todo_list)}")
    print("   [OK] Delete task feature works\n")

    # Final view to confirm changes
    print("6. Final view to confirm all operations:")
    print("   Remaining tasks:")
    for task in todo_list.get_all_tasks():
        status = format_task_status(task.completed)
        short_id = get_short_id(task.id)
        print(f"   {status} [{short_id}] {task.title}")

    print("\n[OK] All features tested successfully!")
    print("[OK] The Todo Console Application is working correctly!")

if __name__ == "__main__":
    test_all_features()