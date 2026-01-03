# Todo Console Application

A simple, in-memory todo list application built with Python. This console application allows you to manage your tasks efficiently with a command-line interface.

## Features

- Add new tasks with title and description
- Delete tasks by ID
- Update task title and description
- View all tasks with their status ([X] for complete, [ ] for incomplete)
- Toggle task completion status
- In-memory storage (no database required)

## Requirements

- Python 3.13 or higher

## Setup and Run Instructions

1. Navigate to the project directory:
   ```bash
   cd todo_app
   ```

2. Run the application:
   ```bash
   python src/main.py
   ```

## Usage

Once the application is running, you'll see the prompt `todo>`. Here are the available commands:

- `add <title> [description]` - Add a new task
- `delete <task_id>` - Delete a task by ID
- `update <task_id> [title] [description]` - Update a task
- `view` - View all tasks
- `toggle <task_id>` - Toggle task completion status
- `help` - Show help message
- `exit` - Exit the application

### Example Commands

```
todo> add Buy groceries Get milk, bread, and eggs
todo> add Complete project proposal
todo> view
todo> toggle <task_id>
todo> update <task_id> Updated title
todo> delete <task_id>
todo> exit
```

### Example Run Output

```
Welcome to the Todo Console Application!
Type 'help' for available commands or 'exit' to quit.

todo> add Buy groceries Get milk, bread, and eggs
Added task: [a1b2c3d4] Buy groceries

todo> add Complete project
Added task: [e5f6g7h8] Complete project

todo> view

--- YOUR TASKS ---
[ ] [a1b2c3d4] Buy groceries
    Description: Get milk, bread, and eggs
[ ] [e5f6g7h8] Complete project
------------------

todo> toggle a1b2c3d4
Toggled task a1b2c3d4 as completed

todo> view

--- YOUR TASKS ---
[X] [a1b2c3d4] Buy groceries
    Description: Get milk, bread, and eggs
[ ] [e5f6g7h8] Complete project
------------------

todo> update e5f6g7h8 Finish project
Updated task with ID: e5f6g7h8

todo> view

--- YOUR TASKS ---
[X] [a1b2c3d4] Buy groceries
    Description: Get milk, bread, and eggs
[ ] [e5f6g7h8] Finish project
------------------

todo> delete e5f6g7h8
Deleted task with ID: e5f6g7h8

todo> view

--- YOUR TASKS ---
[X] [a1b2c3d4] Buy groceries
    Description: Get milk, bread, and eggs
------------------

todo> exit
Goodbye!
```

## Project Structure

```
todo_app/
├── src/
│   ├── todo.py          # Task and TodoList classes
│   ├── main.py          # CLI loop and main application logic
│   └── utils.py         # Utility functions
├── README.md            # This file
└── QWEN.md              # Information about code generation
```

## Technologies Used

- Python 3.13+
- UUID for unique task IDs
- Standard Python libraries only

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add some amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).