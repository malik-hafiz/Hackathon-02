"""
Utility functions for the Todo Console Application.
"""
import re
from typing import List


def validate_task_id(task_id: str) -> bool:
    """
    Validate if the provided task ID is a valid UUID format.
    
    Args:
        task_id (str): Task ID to validate
        
    Returns:
        bool: True if valid UUID format, False otherwise
    """
    uuid_pattern = re.compile(
        r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$',
        re.IGNORECASE
    )
    return bool(uuid_pattern.match(task_id))


def format_task_status(completed: bool) -> str:
    """
    Format the task status as a visual indicator.

    Args:
        completed (bool): Whether the task is completed

    Returns:
        str: [X] if completed, [ ] if not completed
    """
    return "[X]" if completed else "[ ]"


def truncate_text(text: str, max_length: int = 50) -> str:
    """
    Truncate text to a maximum length, adding ellipsis if truncated.
    
    Args:
        text (str): Text to truncate
        max_length (int): Maximum length of the text
        
    Returns:
        str: Truncated text with ellipsis if needed
    """
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."

def get_short_id(task_id: str, length: int = 8) -> str:
    """
    Get a shortened version of the task ID.
    
    Args:
        task_id (str): Full task ID
        length (int): Length of the shortened ID (default 8)
        
    Returns:
        str: Shortened task ID
    """
    return task_id[:length]