#!/usr/bin/env python3
"""
Todo List Application
A simple command-line todo list manager with persistent storage.
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional


class TodoList:
    """A simple todo list manager with persistent storage."""
    
    def __init__(self, data_file: str = "todos.json"):
        """Initialize the todo list with a data file."""
        self.data_file = data_file
        self.todos: List[Dict] = self.load_todos()
        
    def load_todos(self) -> List[Dict]:
        """Load todos from the JSON file."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return []
        return []
    
    def save_todos(self) -> None:
        """Save todos to the JSON file."""
        with open(self.data_file, 'w') as f:
            json.dump(self.todos, f, indent=2)
    
    def add_todo(self, task: str, priority: str = "medium", parent_id: int = None) -> int:
        """Add a new todo item."""
        # Generate new ID
        new_id = max([todo["id"] for todo in self.todos], default=0) + 1
        
        # Validate parent_id if provided
        if parent_id is not None:
            parent_todo = self.find_todo_by_id(parent_id)
            if not parent_todo:
                print(f"❌ Parent task with ID {parent_id} not found.")
                return None
            if parent_todo.get("parent_id") is not None:
                print(f"❌ Cannot add subtask to another subtask. Use the main task instead.")
                return None
        
        todo = {
            "id": new_id,
            "task": task,
            "completed": False,
            "priority": priority.lower(),
            "created_at": datetime.now().isoformat(),
            "completed_at": None,
            "parent_id": parent_id,
            "subtasks": []
        }
        
        self.todos.append(todo)
        
        # Update parent's subtasks list if this is a subtask
        if parent_id is not None:
            parent_todo = self.find_todo_by_id(parent_id)
            if parent_todo:
                if "subtasks" not in parent_todo:
                    parent_todo["subtasks"] = []
                parent_todo["subtasks"].append(new_id)
        
        self.save_todos()
        
        if parent_id:
            print(f"✅ Added subtask: '{task}' to task #{parent_id} with priority '{priority}'")
        else:
            print(f"✅ Added task: '{task}' with priority '{priority}'")
        
        return new_id
    
    def view_todos(self, show_completed: bool = False) -> None:
        """Display all todos with hierarchical structure."""
        if not self.todos:
            print("📝 No todos found. Add some tasks to get started!")
            return
        
        # Get main tasks (not subtasks) first
        main_todos = [
            todo for todo in self.todos 
            if todo.get("parent_id") is None and (show_completed or not todo["completed"])
        ]
        
        if not main_todos:
            if show_completed:
                print("✅ No main tasks found.")
            else:
                print("🎉 All main tasks completed!")
            return
        
        # Sort by priority (high > medium > low) and then by creation date
        priority_order = {"high": 0, "medium": 1, "low": 2}
        main_todos.sort(key=lambda x: (
            priority_order.get(x["priority"], 1),
            x["created_at"]
        ))
        
        print("\n" + "="*50)
        print("📋 TODO LIST")
        print("="*50)
        
        for todo in main_todos:
            self._print_todo(todo, indent=0, show_completed=show_completed)
            
            # Print subtasks
            subtasks = self._get_subtasks(todo["id"], show_completed)
            for subtask in subtasks:
                self._print_todo(subtask, indent=1, show_completed=show_completed)
    
    def _get_subtasks(self, parent_id: int, show_completed: bool = False) -> List[Dict]:
        """Get subtasks for a parent task."""
        subtasks = [
            todo for todo in self.todos 
            if todo.get("parent_id") == parent_id and (show_completed or not todo["completed"])
        ]
        
        # Sort subtasks by creation date
        subtasks.sort(key=lambda x: x["created_at"])
        return subtasks
    
    def _print_todo(self, todo: Dict, indent: int = 0, show_completed: bool = False) -> None:
        """Print a single todo with proper indentation."""
        status = "✅" if todo["completed"] else "⏳"
        priority_emoji = {"high": "🔥", "medium": "📝", "low": "💭"}
        priority_symbol = priority_emoji.get(todo["priority"], "📝")
        
        created_date = datetime.fromisoformat(todo["created_at"]).strftime("%Y-%m-%d %H:%M")
        
        # Add indentation for subtasks
        indent_str = "    " * indent + ("└─ " if indent > 0 else "")
        
        print(f"{indent_str}{status} [{todo['id']}] {priority_symbol} {todo['task']}")
        print(f"{indent_str}    Priority: {todo['priority'].upper()} | Created: {created_date}")
        
        if todo["completed"] and todo.get("completed_at"):
            completed_date = datetime.fromisoformat(todo["completed_at"]).strftime("%Y-%m-%d %H:%M")
            print(f"{indent_str}    Completed: {completed_date}")
        
        # Show subtask count for main tasks
        if indent == 0 and "subtasks" in todo and todo["subtasks"]:
            subtask_count = len(todo["subtasks"])
            completed_subtasks = len([
                st for st in self.todos 
                if st.get("parent_id") == todo["id"] and st["completed"]
            ])
            print(f"{indent_str}    Subtasks: {completed_subtasks}/{subtask_count} completed")
        
        print()
    
    def complete_todo(self, task_id: int) -> bool:
        """Mark a todo as completed and handle subtasks accordingly."""
        todo = self.find_todo_by_id(task_id)
        if not todo:
            print(f"❌ Task with ID {task_id} not found.")
            return False
            
        if todo["completed"]:
            print(f"⚠️  Task '{todo['task']}' is already completed!")
            return False
        
        # If this is a subtask, check if we should auto-complete the parent
        if todo.get("parent_id"):
            # Mark this subtask as completed
            todo["completed"] = True
            todo["completed_at"] = datetime.now().isoformat()
            
            # Check if all subtasks of the parent are now completed
            parent = self.find_todo_by_id(todo["parent_id"])
            if parent and not parent["completed"]:
                subtasks = self._get_subtasks(parent["id"])
                if all(subtask["completed"] for subtask in subtasks):
                    parent["completed"] = True
                    parent["completed_at"] = datetime.now().isoformat()
                    print(f"✅ Completed subtask: '{todo['task']}'")
                    print(f"🎉 All subtasks completed! Auto-completed parent task: '{parent['task']}'")
                else:
                    print(f"✅ Completed subtask: '{todo['task']}'")
            else:
                print(f"✅ Completed subtask: '{todo['task']}'")
        else:
            # This is a main task - check for incomplete subtasks
            subtasks = self._get_subtasks(task_id)
            incomplete_subtasks = [s for s in subtasks if not s["completed"]]
            
            if incomplete_subtasks:
                # Mark all subtasks as completed when parent is completed
                for subtask in incomplete_subtasks:
                    subtask["completed"] = True
                    subtask["completed_at"] = datetime.now().isoformat()
                
                todo["completed"] = True
                todo["completed_at"] = datetime.now().isoformat()
                print(f"✅ Completed task: '{todo['task']}'")
                print(f"🎯 Auto-completed {len(incomplete_subtasks)} remaining subtasks")
            else:
                # No subtasks or all subtasks already completed
                todo["completed"] = True
                todo["completed_at"] = datetime.now().isoformat()
                print(f"✅ Completed task: '{todo['task']}'")
        
        self.save_todos()
        return True
    
    def uncomplete_todo(self, task_id: int) -> bool:
        """Mark a completed todo as incomplete and handle parent-subtask relationships."""
        todo = self.find_todo_by_id(task_id)
        if not todo:
            print(f"❌ Task with ID {task_id} not found.")
            return False
            
        if not todo["completed"]:
            print(f"⚠️  Task '{todo['task']}' is not completed yet!")
            return False
        
        # Mark the task as incomplete
        todo["completed"] = False
        if "completed_at" in todo:
            del todo["completed_at"]
        
        # If this is a main task being marked incomplete, mark parent as incomplete too
        if todo.get("parent_id") is None:
            # This is a main task - just mark it incomplete
            print(f"🔄 Marked task as incomplete: '{todo['task']}'")
        else:
            # This is a subtask - if parent is completed, mark parent as incomplete too
            parent = self.find_todo_by_id(todo["parent_id"])
            if parent and parent["completed"]:
                parent["completed"] = False
                if "completed_at" in parent:
                    del parent["completed_at"]
                print(f"🔄 Marked subtask as incomplete: '{todo['task']}'")
                print(f"🔄 Auto-marked parent task as incomplete: '{parent['task']}'")
            else:
                print(f"🔄 Marked subtask as incomplete: '{todo['task']}'")
        
        self.save_todos()
        return True
    
    def delete_todo(self, task_id: int) -> bool:
        """Delete a todo item and its subtasks."""
        todo = self.find_todo_by_id(task_id)
        if todo:
            task_name = todo["task"]
            
            # If this is a main task, delete all its subtasks first
            if todo.get("parent_id") is None and "subtasks" in todo and todo["subtasks"]:
                subtask_ids = todo["subtasks"].copy()
                for subtask_id in subtask_ids:
                    self.delete_todo(subtask_id)
            
            # If this is a subtask, remove it from parent's subtasks list
            if todo.get("parent_id") is not None:
                parent_todo = self.find_todo_by_id(todo["parent_id"])
                if parent_todo and "subtasks" in parent_todo:
                    parent_todo["subtasks"] = [
                        sid for sid in parent_todo["subtasks"] if sid != task_id
                    ]
            
            # Remove the todo itself
            self.todos = [t for t in self.todos if t["id"] != task_id]
            self.save_todos()
            print(f"🗑️  Deleted task: '{task_name}'")
            return True
        else:
            print(f"❌ Task with ID {task_id} not found.")
            return False
    
    def find_todo_by_id(self, task_id: int) -> Optional[Dict]:
        """Find a todo by its ID."""
        return next((todo for todo in self.todos if todo["id"] == task_id), None)
    
    def get_stats(self) -> None:
        """Display statistics about the todo list."""
        total = len(self.todos)
        completed = sum(1 for todo in self.todos if todo["completed"])
        pending = total - completed
        
        if total == 0:
            print("📊 No tasks to show statistics for.")
            return
        
        completion_rate = (completed / total) * 100 if total > 0 else 0
        
        print("\n" + "="*30)
        print("📊 TODO STATISTICS")
        print("="*30)
        print(f"Total tasks: {total}")
        print(f"Completed: {completed}")
        print(f"Pending: {pending}")
        print(f"Completion rate: {completion_rate:.1f}%")
        
        # Priority breakdown
        priority_count = {}
        for todo in self.todos:
            if not todo["completed"]:
                priority = todo["priority"]
                priority_count[priority] = priority_count.get(priority, 0) + 1
        
        if priority_count:
            print("\nPending tasks by priority:")
            for priority in ["high", "medium", "low"]:
                count = priority_count.get(priority, 0)
                if count > 0:
                    emoji = {"high": "🔥", "medium": "📝", "low": "💭"}[priority]
                    print(f"  {emoji} {priority.upper()}: {count}")


def print_help():
    """Print help information."""
    print("\n" + "="*50)
    print("📚 TODO LIST HELP")
    print("="*50)
    print("Commands:")
    print("  add <task> [priority]     - Add a new task (priority: high/medium/low)")
    print("  list                      - Show pending tasks")
    print("  listall                   - Show all tasks (including completed)")
    print("  complete <id>             - Mark task as completed")
    print("  uncomplete <id>           - Mark task as incomplete")
    print("  delete <id>               - Delete a task")
    print("  stats                     - Show statistics")
    print("  help                      - Show this help message")
    print("  quit                      - Exit the application")
    print("\nExamples:")
    print("  add 'Buy groceries' high")
    print("  add 'Read a book'")
    print("  complete 1")
    print("  uncomplete 2")
    print("  delete 3")


def main():
    """Main application loop."""
    todo_list = TodoList()
    
    print("🎯 Welcome to your Todo List Manager!")
    print("Type 'help' to see available commands.\n")
    
    while True:
        try:
            command = input("📝 Enter command: ").strip().lower()
            
            if command == "quit" or command == "exit":
                print("👋 Goodbye! Stay productive!")
                break
            
            elif command == "help":
                print_help()
            
            elif command == "list":
                todo_list.view_todos()
            
            elif command == "listall":
                todo_list.view_todos(show_completed=True)
            
            elif command == "stats":
                todo_list.get_stats()
            
            elif command.startswith("add "):
                parts = command[4:].split()
                if len(parts) == 0:
                    print("❌ Please provide a task description.")
                    continue
                
                # Handle quoted tasks
                if command[4:].startswith('"') or command[4:].startswith("'"):
                    quote_char = command[4]
                    end_quote = command.find(quote_char, 5)
                    if end_quote != -1:
                        task = command[5:end_quote]
                        remaining = command[end_quote + 1:].strip()
                        priority = remaining if remaining in ["high", "medium", "low"] else "medium"
                    else:
                        print("❌ Missing closing quote for task description.")
                        continue
                else:
                    # Find the last word and check if it's a priority
                    if parts[-1] in ["high", "medium", "low"]:
                        priority = parts[-1]
                        task = " ".join(parts[:-1])
                    else:
                        priority = "medium"
                        task = " ".join(parts)
                
                todo_list.add_todo(task, priority)
            
            elif command.startswith("complete "):
                try:
                    task_id = int(command[9:])
                    todo_list.complete_todo(task_id)
                except ValueError:
                    print("❌ Please provide a valid task ID number.")
            
            elif command.startswith("uncomplete "):
                try:
                    task_id = int(command[11:])
                    todo_list.uncomplete_todo(task_id)
                except ValueError:
                    print("❌ Please provide a valid task ID number.")
            
            elif command.startswith("delete "):
                try:
                    task_id = int(command[7:])
                    todo_list.delete_todo(task_id)
                except ValueError:
                    print("❌ Please provide a valid task ID number.")
            
            elif command == "":
                continue
            
            else:
                print("❌ Unknown command. Type 'help' to see available commands.")
        
        except KeyboardInterrupt:
            print("\n👋 Goodbye! Stay productive!")
            break
        except Exception as e:
            print(f"❌ An error occurred: {e}")


if __name__ == "__main__":
    main()
