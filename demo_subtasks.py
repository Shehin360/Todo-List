#!/usr/bin/env python3
"""
Comprehensive demo script showcasing the Todo List Application with subtasks
This demonstrates both the CLI interface and the subtask functionality.
"""

from todo import TodoList

def demo_subtasks():
    """Demonstrate the subtasks functionality with a realistic example."""
    print("🎯 Todo List Application - Subtasks Demo")
    print("="*50)
    
    # Create a new todo list instance for demo
    todo_list = TodoList("subtasks_demo.json")
    
    # Clear any existing data for clean demo
    todo_list.todos = []
    
    print("\n🌟 Creating a realistic project with subtasks...")
    
    # Create a main project task
    project_id = todo_list.add_todo("Launch New Website", "high")
    
    # Add subtasks for the project
    print("\n📋 Adding subtasks to the project:")
    design_id = todo_list.add_todo("Design website mockups", "high", project_id)
    frontend_id = todo_list.add_todo("Develop frontend", "high", project_id)
    backend_id = todo_list.add_todo("Build backend API", "medium", project_id)
    testing_id = todo_list.add_todo("Test all functionality", "medium", project_id)
    deploy_id = todo_list.add_todo("Deploy to production", "low", project_id)
    
    # Create another main task with subtasks
    print("\n🛒 Creating a shopping task with subtasks:")
    shopping_id = todo_list.add_todo("Weekly Grocery Shopping", "medium")
    fruits_id = todo_list.add_todo("Buy fruits (apples, bananas)", "low", shopping_id)
    vegetables_id = todo_list.add_todo("Buy vegetables (carrots, lettuce)", "low", shopping_id)
    dairy_id = todo_list.add_todo("Buy dairy products (milk, cheese)", "medium", shopping_id)
    
    # Display the current structure
    print("\n📋 Current task structure:")
    todo_list.view_todos()
    
    # Demonstrate smart completion - complete some individual subtasks
    print("\n✅ Completing some development subtasks...")
    todo_list.complete_todo(design_id)
    todo_list.complete_todo(frontend_id)
    
    print("\n📊 Status after completing some subtasks:")
    todo_list.view_todos()
    
    # Complete all remaining subtasks for the project
    print("\n✅ Completing all remaining project subtasks...")
    todo_list.complete_todo(backend_id)
    todo_list.complete_todo(testing_id)
    todo_list.complete_todo(deploy_id)
    
    print("\n🎉 Notice how the main project task auto-completed:")
    todo_list.view_todos()
    
    # Demonstrate completing a main task with incomplete subtasks
    print("\n🛍️ Completing the shopping task (with incomplete subtasks)...")
    todo_list.complete_todo(shopping_id)
    
    print("\n📋 All subtasks were auto-completed:")
    todo_list.view_todos()
    
    # Demonstrate uncompleting behavior
    print("\n🔄 Demonstrating uncomplete behavior...")
    todo_list.uncomplete_todo(fruits_id)
    
    print("\n📋 Notice how the parent task became incomplete too:")
    todo_list.view_todos()
    
    # Show statistics
    print("\n📊 Final Statistics:")
    todo_list.get_stats()
    
    print("\n✨ Demo completed! Check 'subtasks_demo.json' for the saved data.")
    print("🚀 Start the web application with 'make run-web' to see the visual interface!")

def demo_edge_cases():
    """Demonstrate edge cases and advanced features."""
    print("\n" + "="*50)
    print("🔍 Advanced Features & Edge Cases Demo")
    print("="*50)
    
    todo_list = TodoList("edge_cases_demo.json")
    todo_list.todos = []  # Clear for clean demo
    
    # Test mixed priority subtasks
    print("\n🎯 Creating a task with mixed priority subtasks:")
    urgent_project = todo_list.add_todo("Handle Urgent Client Request", "high")
    todo_list.add_todo("Emergency bug fix", "high", urgent_project)
    todo_list.add_todo("Write incident report", "medium", urgent_project)
    todo_list.add_todo("Update documentation", "low", urgent_project)
    
    # Test single subtask completion
    print("\n🔧 Creating a maintenance task:")
    maintenance_id = todo_list.add_todo("System Maintenance", "medium")
    backup_id = todo_list.add_todo("Create system backup", "high", maintenance_id)
    
    todo_list.view_todos()
    
    # Complete the single subtask
    print("\n✅ Completing the single subtask:")
    todo_list.complete_todo(backup_id)
    
    print("\n📋 Parent task auto-completed:")
    todo_list.view_todos()
    
    # Test deletion of main task with subtasks
    print("\n🗑️ Testing deletion of main task with subtasks:")
    print("Before deletion - 2 main tasks, 4 subtasks total")
    todo_list.delete_todo(urgent_project)
    print("After deletion:")
    todo_list.view_todos()
    
    print("\n🎉 Edge cases demo completed!")

if __name__ == "__main__":
    demo_subtasks()
    demo_edge_cases()
    
    print("\n" + "🌟"*20)
    print("✨ Complete Todo List Demo Finished!")
    print("🌟"*20)
    print("\nNext steps:")
    print("1. Run 'make run-web' to start the web interface")
    print("2. Open http://localhost:5001 in your browser")
    print("3. Try creating tasks and subtasks in the web UI")
    print("4. Experience the smart completion behavior!")
    print("5. Run 'make test-all' to run all tests")
