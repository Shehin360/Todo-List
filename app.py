#!/usr/bin/env python3
"""
Flask Web Application for Todo List
A modern web interface for the todo list application.
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_cors import CORS
from todo import TodoList
import os

app = Flask(__name__)
CORS(app)

# Initialize the todo list with a default file
todo_list = TodoList("web_todos.json")

@app.route('/')
def index():
    """Main page displaying the todo list."""
    return render_template('index.html')

@app.route('/api/todos')
def get_todos():
    """API endpoint to get all todos with hierarchical structure."""
    todos = []
    for todo in todo_list.todos:
        todos.append({
            'id': todo['id'],
            'task': todo['task'],
            'priority': todo['priority'],
            'completed': todo['completed'],
            'created_at': todo['created_at'],
            'completed_at': todo.get('completed_at'),
            'parent_id': todo.get('parent_id'),
            'subtasks': todo.get('subtasks', [])
        })
    return jsonify(todos)

@app.route('/api/todos', methods=['POST'])
def add_todo():
    """API endpoint to add a new todo."""
    data = request.get_json()
    task = data.get('task', '').strip()
    priority = data.get('priority', 'medium')
    parent_id = data.get('parent_id')
    
    if not task:
        return jsonify({'error': 'Task cannot be empty'}), 400
    
    if priority not in ['low', 'medium', 'high']:
        return jsonify({'error': 'Priority must be low, medium, or high'}), 400
    
    # Validate parent_id if provided
    if parent_id is not None:
        parent_todo = todo_list.find_todo_by_id(parent_id)
        if not parent_todo:
            return jsonify({'error': f'Parent task with ID {parent_id} not found'}), 400
        if parent_todo.get('parent_id') is not None:
            return jsonify({'error': 'Cannot add subtask to another subtask'}), 400
    
    todo_id = todo_list.add_todo(task, priority, parent_id)
    if todo_id is None:
        return jsonify({'error': 'Failed to add todo'}), 400
    
    return jsonify({'id': todo_id, 'message': 'Todo added successfully'}), 201

@app.route('/api/todos/<int:todo_id>/complete', methods=['PUT'])
def complete_todo(todo_id):
    """API endpoint to complete a todo."""
    success = todo_list.complete_todo(todo_id)
    if success:
        return jsonify({'message': 'Todo completed successfully'})
    else:
        return jsonify({'error': 'Todo not found'}), 404

@app.route('/api/todos/<int:todo_id>/uncomplete', methods=['PUT'])
def uncomplete_todo(todo_id):
    """API endpoint to mark a todo as incomplete."""
    success = todo_list.uncomplete_todo(todo_id)
    if success:
        return jsonify({'message': 'Todo marked as incomplete'})
    else:
        return jsonify({'error': 'Todo not found'}), 404

@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """API endpoint to delete a todo."""
    success = todo_list.delete_todo(todo_id)
    if success:
        return jsonify({'message': 'Todo deleted successfully'})
    else:
        return jsonify({'error': 'Todo not found'}), 404

@app.route('/api/stats')
def get_stats():
    """API endpoint to get todo statistics."""
    total = len(todo_list.todos)
    completed = sum(1 for todo in todo_list.todos if todo['completed'])
    pending = total - completed
    
    priority_counts = {'low': 0, 'medium': 0, 'high': 0}
    for todo in todo_list.todos:
        if not todo['completed']:
            priority_counts[todo['priority']] += 1
    
    return jsonify({
        'total': total,
        'completed': completed,
        'pending': pending,
        'priority_counts': priority_counts
    })

@app.route('/api/clear-completed', methods=['DELETE'])
def clear_completed():
    """API endpoint to delete all completed todos."""
    completed_todos = [todo for todo in todo_list.todos if todo['completed']]
    count = 0
    
    for todo in completed_todos:
        if todo_list.delete_todo(todo['id']):
            count += 1
    
    return jsonify({'message': f'Deleted {count} completed todos'})

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    if not os.path.exists('templates'):
        os.makedirs('templates')
    if not os.path.exists('static'):
        os.makedirs('static')
        os.makedirs('static/css')
        os.makedirs('static/js')
    
    app.run(debug=True, host='0.0.0.0', port=5001)
