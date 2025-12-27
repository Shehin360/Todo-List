#!/usr/bin/env python3
"""
Test script for subtasks functionality
"""

import os
import json
import tempfile
from todo import TodoList

def test_subtasks():
    """Test subtasks functionality including auto-completion behavior."""
    print("🧪 Testing Subtasks Functionality")
    print("="*40)
    
    # Create a temporary file for testing
    temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
    temp_file.close()
    
    try:
        # Initialize todo list with temp file
        todo_list = TodoList(temp_file.name)
        
        # Test 1: Add main task and subtasks
        print("\nTest 1: Adding main task and subtasks...")
        main_id = todo_list.add_todo("Complete project", "high")
        subtask1_id = todo_list.add_todo("Design mockups", "medium", main_id)
        subtask2_id = todo_list.add_todo("Write code", "high", main_id)
        subtask3_id = todo_list.add_todo("Test application", "medium", main_id)
        
        assert len(todo_list.todos) == 4
        print("✅ Main task and subtasks added successfully")
        
        # Test 2: Complete one subtask - parent should remain incomplete
        print("\nTest 2: Completing one subtask...")
        todo_list.complete_todo(subtask1_id)
        main_task = todo_list.find_todo_by_id(main_id)
        assert main_task["completed"] == False
        print("✅ Parent task remains incomplete when only one subtask is completed")
        
        # Test 3: Complete all subtasks - parent should auto-complete
        print("\nTest 3: Completing remaining subtasks...")
        todo_list.complete_todo(subtask2_id)
        main_task = todo_list.find_todo_by_id(main_id)
        assert main_task["completed"] == False  # Still incomplete
        
        # Complete the last subtask
        todo_list.complete_todo(subtask3_id)
        main_task = todo_list.find_todo_by_id(main_id)
        assert main_task["completed"] == True  # Should auto-complete
        print("✅ Parent task auto-completed when all subtasks are completed")
        
        # Test 4: Uncomplete a subtask - parent should become incomplete
        print("\nTest 4: Uncompleting a subtask...")
        todo_list.uncomplete_todo(subtask1_id)
        main_task = todo_list.find_todo_by_id(main_id)
        assert main_task["completed"] == False
        subtask1 = todo_list.find_todo_by_id(subtask1_id)
        assert subtask1["completed"] == False
        print("✅ Parent task becomes incomplete when subtask is uncompleted")
        
        # Test 5: Complete main task with incomplete subtasks
        print("\nTest 5: Completing main task with incomplete subtasks...")
        # First make sure subtask1 is incomplete
        todo_list.uncomplete_todo(subtask1_id)
        
        # Now complete the main task
        todo_list.complete_todo(main_id)
        main_task = todo_list.find_todo_by_id(main_id)
        subtask1 = todo_list.find_todo_by_id(subtask1_id)
        
        assert main_task["completed"] == True
        assert subtask1["completed"] == True  # Should be auto-completed
        print("✅ Incomplete subtasks auto-completed when main task is completed")
        
        # Test 6: Data persistence
        print("\nTest 6: Testing data persistence...")
        new_todo_list = TodoList(temp_file.name)
        assert len(new_todo_list.todos) == 4
        main_task = new_todo_list.find_todo_by_id(main_id)
        assert main_task["completed"] == True
        print("✅ Subtask data persisted successfully")
        
        print("\n🎉 All subtask tests passed!")
        
        # Display final state
        print("\n📋 Final task structure:")
        new_todo_list.view_todos(show_completed=True)
        
    except AssertionError as e:
        print(f"❌ Test failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False
    finally:
        # Clean up temp file
        if os.path.exists(temp_file.name):
            os.unlink(temp_file.name)
    
    return True

def test_edge_cases():
    """Test edge cases for subtasks."""
    print("\n🔍 Testing Subtask Edge Cases")
    print("="*35)
    
    temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
    temp_file.close()
    
    try:
        todo_list = TodoList(temp_file.name)
        
        # Test: Delete main task with subtasks
        print("Test: Deleting main task with subtasks...")
        main_id = todo_list.add_todo("Main task", "medium")
        sub_id = todo_list.add_todo("Subtask", "low", main_id)
        
        original_count = len(todo_list.todos)
        todo_list.delete_todo(main_id)
        
        # Should delete both main task and subtask
        assert len(todo_list.todos) < original_count
        print("✅ Main task deletion handled correctly")
        
        # Test: Prevent nested subtasks
        print("\nTest: Preventing nested subtasks...")
        main_id2 = todo_list.add_todo("Another main task", "high")
        sub_id2 = todo_list.add_todo("Another subtask", "medium", main_id2)
        
        # Try to add a subtask to a subtask (should fail in the web API)
        # This test verifies the data structure is correct
        subtask = todo_list.find_todo_by_id(sub_id2)
        assert subtask.get("parent_id") == main_id2
        print("✅ Subtask structure is correct")
        
        print("\n🎉 Edge case tests passed!")
        
    except Exception as e:
        print(f"❌ Edge case test failed: {e}")
        return False
    finally:
        if os.path.exists(temp_file.name):
            os.unlink(temp_file.name)
    
    return True

if __name__ == "__main__":
    success1 = test_subtasks()
    success2 = test_edge_cases()
    
    if success1 and success2:
        print("\n✨ All subtask tests completed successfully!")
        print("🚀 The todo app with subtasks is ready to use!")
    else:
        print("\n❌ Some tests failed. Please check the implementation.")
