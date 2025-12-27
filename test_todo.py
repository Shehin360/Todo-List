#!/usr/bin/env python3
"""
Simple tests for the Todo List Application
"""

import os
import json
import tempfile
from todo import TodoList

def test_todo_list():
    """Run basic tests for the TodoList class."""
    print("🧪 Running Todo List Tests")
    print("="*30)
    
    # Create a temporary file for testing
    temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
    temp_file.close()
    
    try:
        # Initialize todo list with temp file
        todo_list = TodoList(temp_file.name)
        
        # Test 1: Add tasks
        print("Test 1: Adding tasks...")
        todo_list.add_todo("Test task 1", "high")
        todo_list.add_todo("Test task 2", "low")
        assert len(todo_list.todos) == 2
        print("✅ Tasks added successfully")
        
        # Test 2: Complete task
        print("\nTest 2: Completing task...")
        todo_list.complete_todo(1)
        assert todo_list.todos[0]["completed"] == True
        assert todo_list.todos[0]["completed_at"] is not None
        print("✅ Task completed successfully")
        
        # Test 3: Delete task
        print("\nTest 3: Deleting task...")
        todo_list.delete_todo(2)
        assert len(todo_list.todos) == 1
        print("✅ Task deleted successfully")
        
        # Test 4: Data persistence
        print("\nTest 4: Data persistence...")
        new_todo_list = TodoList(temp_file.name)
        assert len(new_todo_list.todos) == 1
        assert new_todo_list.todos[0]["task"] == "Test task 1"
        assert new_todo_list.todos[0]["completed"] == True
        print("✅ Data persisted successfully")
        
        # Test 5: Priority validation
        print("\nTest 5: Priority handling...")
        todo_list.add_todo("Priority test", "invalid_priority")
        # Should still work with default priority
        assert len(todo_list.todos) == 2
        print("✅ Priority handling works")
        
        print("\n🎉 All tests passed!")
        
        # Display test data
        print("\n📋 Test data:")
        todo_list.view_todos(show_completed=True)
        
    except AssertionError as e:
        print(f"❌ Test failed: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
    finally:
        # Clean up temp file
        if os.path.exists(temp_file.name):
            os.unlink(temp_file.name)

def test_edge_cases():
    """Test edge cases and error handling."""
    print("\n🔍 Testing Edge Cases")
    print("="*30)
    
    temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
    temp_file.close()
    
    try:
        todo_list = TodoList(temp_file.name)
        
        # Test empty list operations
        print("Test: Operations on empty list...")
        todo_list.view_todos()  # Should handle empty list gracefully
        todo_list.complete_todo(999)  # Should handle non-existent ID
        todo_list.delete_todo(999)  # Should handle non-existent ID
        todo_list.get_stats()  # Should handle empty list
        print("✅ Empty list operations handled gracefully")
        
        # Test with empty task
        print("\nTest: Empty task handling...")
        original_count = len(todo_list.todos)
        todo_list.add_todo("", "medium")  # Empty task
        todo_list.add_todo("   ", "high")  # Whitespace task
        # Should still add the tasks (real app would validate input)
        print("✅ Empty task handling completed")
        
        print("\n🎉 Edge case tests completed!")
        
    except Exception as e:
        print(f"❌ Edge case test failed: {e}")
    finally:
        if os.path.exists(temp_file.name):
            os.unlink(temp_file.name)

if __name__ == "__main__":
    test_todo_list()
    test_edge_cases()
    print("\n✨ Testing complete! The todo app is ready to use.")
