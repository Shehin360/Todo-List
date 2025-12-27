# 📝## ✨ Features

- **🌐 Web Interface**: Beautiful, responsive web UI with modern design
- **📱 Mobile Friendly**: Works perfectly on desktop, tablet, and mobile devices
- **💻 Command Line**: Traditional CLI interface for terminal enthusiasts
- **🔗 Subtasks**: Create hierarchical tasks with automatic parent-child completion logic
- **📊 Real-time Statistics**: Live dashboard showing task completion metrics
- **🎯 Priority System**: Organize tasks by importance (High, Medium, Low)
- **✅ Smart Completion**: Auto-complete subtasks when parent is completed, and vice versa
- **📅 Timestamps**: Track when tasks were created and completed
- **💾 Persistent Storage**: All data saved automatically in JSON format
- **🔄 Live Updates**: Web interface updates in real-time
- **🎨 Beautiful Design**: Modern, clean interface with smooth animationspplication

A modern todo list manager available in both command-line and web interfaces, written in Python with persistent storage.

## ✨ Features

- **🌐 Web Interface**: Beautiful, responsive web UI with modern design
- **📱 Mobile Friendly**: Works perfectly on desktop, tablet, and mobile devices
- **💻 Command Line**: Traditional CLI interface for terminal enthusiasts
- **📊 Real-time Statistics**: Live dashboard showing task completion metrics
- **🎯 Priority System**: Organize tasks by importance (High, Medium, Low)
- **✅ Task Management**: Add, complete, uncomplete, and delete tasks
- **📅 Timestamps**: Track when tasks were created and completed
- **� Persistent Storage**: All data saved automatically in JSON format
- **🔄 Live Updates**: Web interface updates in real-time
- **🎨 Beautiful Design**: Modern, clean interface with smooth animations

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher

### Installation

1. Clone or download the project to your local machine
2. Navigate to the project directory
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Usage

### Web Application (Recommended)

Start the web server:
```bash
# Using Python directly
python app.py

# Or using Make
make run-web
```

Then open your browser to: **http://localhost:5000**

### Running the Application

```bash
python todo.py
```

Or if you have multiple Python versions:

```bash
python3 todo.py
```

## 📖 Usage

### Available Commands

| Command | Description | Example |
|---------|-------------|---------|
| `add <task> [priority]` | Add a new task with optional priority | `add "Buy groceries" high` |
| `list` | Show all pending tasks | `list` |
| `listall` | Show all tasks (including completed) | `listall` |
| `complete <id>` | Mark a task as completed | `complete 1` |
| `delete <id>` | Delete a task | `delete 2` |
| `stats` | Show statistics about your todos | `stats` |
| `help` | Display help information | `help` |
| `quit` or `exit` | Exit the application | `quit` |

### Priority Levels

- **High** 🔥: Urgent tasks that need immediate attention
- **Medium** 📝: Regular tasks (default priority)
- **Low** 💭: Tasks you can do when you have time

### 🔗 Subtasks Feature

The application supports hierarchical task organization with intelligent completion behavior:

#### How Subtasks Work:
- **Add Subtasks**: Click the "+" button next to any main task to add subtasks
- **Smart Completion**: When you complete a main task, all incomplete subtasks are automatically completed
- **Parent Auto-Complete**: When all subtasks are completed, the parent task is automatically marked as complete
- **Uncomplete Logic**: If you mark a subtask as incomplete, the parent task becomes incomplete too
- **Visual Hierarchy**: Subtasks are displayed indented under their parent tasks
- **No Nesting**: You cannot create subtasks of subtasks (only 2-level hierarchy)

#### Subtask Examples:
```
Main Task: "Plan Birthday Party"
├── Subtask: "Send invitations"
├── Subtask: "Order cake"
└── Subtask: "Buy decorations"
```

When you complete "Plan Birthday Party", all three subtasks are automatically completed. Conversely, when you complete all three subtasks individually, "Plan Birthday Party" is automatically marked as complete.

### Examples

#### Adding Tasks
```
add Buy milk
add "Finish project report" high
add "Call dentist" medium
add "Watch movie" low
```

#### Managing Tasks
```
list                    # View pending tasks
complete 1              # Mark task #1 as completed
delete 3                # Delete task #3
stats                   # View your productivity stats
```

## 💾 Data Storage

The application stores all data in a `todos.json` file in the same directory as the script. This file is automatically created when you add your first task.

### Data Structure
```json
[
  {
    "id": 1,
    "task": "Buy groceries",
    "completed": false,
    "priority": "high",
    "created_at": "2025-12-27T10:30:00.123456",
    "completed_at": null
  }
]
```

## 🎨 Features in Detail

### Smart Task Display
- Tasks are automatically sorted by priority and creation date
- Different emojis for different priority levels
- Timestamps for when tasks were created and completed
- Clean, readable formatting

### Statistics Dashboard
- Total tasks count
- Completion rate percentage
- Breakdown of pending tasks by priority
- Visual progress tracking

### Error Handling
- Graceful handling of invalid inputs
- Helpful error messages
- Data persistence even if the application crashes

## 🔧 Customization

You can easily extend the application by:

1. **Adding new priority levels**: Modify the priority validation in the code
2. **Changing data storage**: Replace JSON with a database
3. **Adding categories**: Extend the todo structure to include categories
4. **Adding due dates**: Include deadline functionality
5. **Adding colors**: Install `colorama` package for colored output

## 🐛 Troubleshooting

### Common Issues

**Permission Denied**
```bash
chmod +x todo.py
```

**Python Not Found**
```bash
python3 todo.py
```

**Data File Corrupted**
If the `todos.json` file gets corrupted, simply delete it and start fresh:
```bash
rm todos.json
```

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

### Ideas for Contributions
- Add due dates for tasks
- Implement task categories
- Add search functionality
- Create a GUI version
- Add export/import features
- Implement task sharing

## 🏆 Productivity Tips

1. **Use priorities wisely**: Don't make everything high priority
2. **Review regularly**: Use `stats` to track your progress
3. **Break down big tasks**: Split large tasks into smaller, manageable ones
4. **Clean up completed tasks**: Use `listall` to review and `delete` old completed tasks
5. **Make it a habit**: Check your todo list first thing in the morning

---

Happy productivity! 🎯
