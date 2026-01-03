"""
This module contains the Task and TodoList classes for the in-memory todo application.
"""
import uuid
from datetime import datetime
from typing import List, Optional


class Task:
    """
    Represents a single task in the todo list.
    
    Attributes:
        id (str): Unique identifier for the task
        title (str): Title of the task
        description (str): Description of the task
        completed (bool): Status of the task (True if completed, False otherwise)
        created_at (datetime): Timestamp when the task was created
    """
    
    def __init__(self, title: str, description: str = ""):
        """
        Initialize a new Task instance.
        
        Args:
            title (str): Title of the task
            description (str, optional): Description of the task. Defaults to "".
        """
        self.id = str(uuid.uuid4())
        self.title = title
        self.description = description
        self.completed = False
        self.created_at = datetime.now()
    
    def __str__(self) -> str:
        """
        String representation of the task.

        Returns:
            str: Formatted string showing task status, title, and description
        """
        status = "[X]" if self.completed else "[ ]"
        return f"[{status}] {self.id[:8]} - {self.title} - {self.description}"
    
    def toggle_status(self) -> None:
        """
        Toggle the completion status of the task.
        """
        self.completed = not self.completed


class TodoList:
    """
    Manages a collection of Task objects in memory.
    
    Attributes:
        tasks (List[Task]): List of all tasks in the todo list
    """
    
    def __init__(self):
        """
        Initialize an empty TodoList.
        """
        self.tasks: List[Task] = []
    
    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the todo list.
        
        Args:
            title (str): Title of the task
            description (str, optional): Description of the task. Defaults to "".
            
        Returns:
            Task: The newly created task object
        """
        task = Task(title, description)
        self.tasks.append(task)
        return task
    
    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id (str): ID of the task to delete
            
        Returns:
            bool: True if task was found and deleted, False otherwise
        """
        for i, task in enumerate(self.tasks):
            if task.id.startswith(task_id) or task.id == task_id:
                del self.tasks[i]
                return True
        return False
    
    def update_task(self, task_id: str, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update a task's title and/or description by its ID.
        
        Args:
            task_id (str): ID of the task to update
            title (Optional[str], optional): New title for the task. Defaults to None.
            description (Optional[str], optional): New description for the task. Defaults to None.
            
        Returns:
            bool: True if task was found and updated, False otherwise
        """
        for task in self.tasks:
            if task.id.startswith(task_id) or task.id == task_id:
                if title is not None:
                    task.title = title
                if description is not None:
                    task.description = description
                return True
        return False
    
    def toggle_task(self, task_id: str) -> bool:
        """
        Toggle the completion status of a task by its ID.
        
        Args:
            task_id (str): ID of the task to toggle
            
        Returns:
            bool: True if task was found and toggled, False otherwise
        """
        for task in self.tasks:
            if task.id.startswith(task_id) or task.id == task_id:
                task.toggle_status()
                return True
        return False
    
    def get_task(self, task_id: str) -> Optional[Task]:
        """
        Get a specific task by its ID.
        
        Args:
            task_id (str): ID of the task to retrieve
            
        Returns:
            Optional[Task]: The task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id.startswith(task_id) or task.id == task_id:
                return task
        return None
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the todo list.
        
        Returns:
            List[Task]: List of all task objects
        """
        return self.tasks
    
    def __len__(self) -> int:
        """
        Get the number of tasks in the todo list.
        
        Returns:
            int: Number of tasks
        """
        return len(self.tasks)