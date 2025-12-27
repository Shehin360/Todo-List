#!/usr/bin/env python3
"""
Example script to demonstrate the Todo List Application
This script shows how to use the TodoList class programmatically.
"""

from todo import TodoList

def demo_todo_list():
    """Demonstrate the todo list functionality."""
    print("🎯 Todo List Application Demo")
    print("="*40)
    
    # Create a new todo list instance
    todo_list = TodoList("demo_todos.json")
    
    # Add some example tasks
    print("\n📝 Adding sample tasks...")
    todo_list.add_todo("Buy groceries", "high")
    todo_list.add_todo("Write project documentation", "medium")
    todo_list.add_todo("Watch a movie", "low")
    todo_list.add_todo("Call dentist for appointment", "high")
    todo_list.add_todo("Read a book", "low")
    
    # Display all tasks
    print("\n📋 Current tasks:")
    todo_list.view_todos()
    
    # Complete some tasks
    print("\n✅ Completing some tasks...")
    todo_list.complete_todo(1)  # Complete "Buy groceries"
    todo_list.complete_todo(3)  # Complete "Watch a movie"
    
    # Show updated list
    print("\n📋 Updated task list:")
    todo_list.view_todos()
    
    # Show all tasks including completed
    print("\n📋 All tasks (including completed):")
    todo_list.view_todos(show_completed=True)
    
    # Show statistics
    print("\n📊 Statistics:")
    todo_list.get_stats()
    
    # Delete a task
    print("\n🗑️  Deleting task #2...")
    todo_list.delete_todo(2)
    
    # Final view
    print("\n📋 Final task list:")
    todo_list.view_todos()
    
    print("\n🎉 Demo completed! Check 'demo_todos.json' for the saved data.")

if __name__ == "__main__":
    demo_todo_list()
