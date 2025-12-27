// Todo List Web App JavaScript with Subtasks Support
class TodoApp {
    constructor() {
        this.todos = [];
        this.currentFilter = 'all';
        this.currentParentId = null;
        this.init();
    }

    init() {
        this.bindEvents();
        this.loadTodos();
        this.loadStats();
    }

    bindEvents() {
        // Add todo form
        document.getElementById('addTodoForm').addEventListener('submit', (e) => {
            e.preventDefault();
            this.addTodo();
        });

        // Filter buttons
        document.querySelectorAll('.filter-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                this.setFilter(e.target.dataset.filter);
            });
        });

        // Clear completed button
        document.getElementById('clearCompleted').addEventListener('click', () => {
            this.clearCompleted();
        });

        // Subtask modal events
        document.getElementById('closeModal').addEventListener('click', () => {
            this.closeSubtaskModal();
        });

        document.getElementById('cancelSubtask').addEventListener('click', () => {
            this.closeSubtaskModal();
        });

        document.getElementById('addSubtaskForm').addEventListener('submit', (e) => {
            e.preventDefault();
            this.addSubtask();
        });

        // Close modal when clicking outside
        document.getElementById('subtaskModal').addEventListener('click', (e) => {
            if (e.target.id === 'subtaskModal') {
                this.closeSubtaskModal();
            }
        });
    }

    async addTodo() {
        const taskInput = document.getElementById('taskInput');
        const prioritySelect = document.getElementById('prioritySelect');
        
        const task = taskInput.value.trim();
        const priority = prioritySelect.value;

        if (!task) {
            this.showToast('Please enter a task!', 'error');
            return;
        }

        try {
            const response = await fetch('/api/todos', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ task, priority })
            });

            if (response.ok) {
                taskInput.value = '';
                this.showToast('Task added successfully!', 'success');
                this.loadTodos();
                this.loadStats();
            } else {
                const error = await response.json();
                this.showToast(error.error || 'Failed to add task', 'error');
            }
        } catch (error) {
            this.showToast('Network error occurred', 'error');
        }
    }

    async loadTodos() {
        try {
            const response = await fetch('/api/todos');
            if (response.ok) {
                this.todos = await response.json();
                this.renderTodos();
            } else {
                this.showToast('Failed to load todos', 'error');
            }
        } catch (error) {
            this.showToast('Network error occurred', 'error');
        }
    }

    async loadStats() {
        try {
            const response = await fetch('/api/stats');
            if (response.ok) {
                const stats = await response.json();
                this.updateStats(stats);
            }
        } catch (error) {
            console.error('Failed to load stats:', error);
        }
    }

    renderTodos() {
        const todoList = document.getElementById('todoList');
        const emptyState = document.getElementById('emptyState');
        
        // Separate main todos and subtasks
        const mainTodos = this.todos.filter(todo => !todo.parent_id);
        
        // Filter main todos based on current filter
        let filteredMainTodos = mainTodos;
        switch (this.currentFilter) {
            case 'pending':
                filteredMainTodos = mainTodos.filter(todo => !todo.completed);
                break;
            case 'completed':
                filteredMainTodos = mainTodos.filter(todo => todo.completed);
                break;
        }

        if (filteredMainTodos.length === 0) {
            todoList.style.display = 'none';
            emptyState.style.display = 'block';
            return;
        }

        todoList.style.display = 'block';
        emptyState.style.display = 'none';

        // Sort by priority and creation date
        const priorityOrder = { 'high': 0, 'medium': 1, 'low': 2 };
        filteredMainTodos.sort((a, b) => {
            const priorityDiff = priorityOrder[a.priority] - priorityOrder[b.priority];
            if (priorityDiff !== 0) return priorityDiff;
            return new Date(a.created_at) - new Date(b.created_at);
        });

        const todosHTML = filteredMainTodos.map(todo => {
            const subtasks = this.getSubtasksForTodo(todo.id);
            return this.createTodoHTML(todo, subtasks);
        }).join('');

        todoList.innerHTML = todosHTML;

        // Bind events for todo items
        this.bindTodoEvents();
    }

    getSubtasksForTodo(parentId) {
        const subtasks = this.todos.filter(todo => todo.parent_id === parentId);
        
        // Filter subtasks based on current filter
        let filteredSubtasks = subtasks;
        switch (this.currentFilter) {
            case 'pending':
                filteredSubtasks = subtasks.filter(todo => !todo.completed);
                break;
            case 'completed':
                filteredSubtasks = subtasks.filter(todo => todo.completed);
                break;
        }
        
        return filteredSubtasks.sort((a, b) => new Date(a.created_at) - new Date(b.created_at));
    }

    createTodoHTML(todo, subtasks = []) {
        const createdDate = new Date(todo.created_at).toLocaleDateString();
        const completedDate = todo.completed_at ? 
            new Date(todo.completed_at).toLocaleDateString() : null;

        const completedSubtasks = subtasks.filter(st => st.completed).length;
        const totalSubtasks = subtasks.length;
        const hasSubtasks = totalSubtasks > 0;
        
        // Calculate progress for main tasks with subtasks
        const progress = hasSubtasks ? (completedSubtasks / totalSubtasks) * 100 : 0;

        const subtasksHTML = subtasks.map(subtask => this.createSubtaskHTML(subtask)).join('');

        return `
            <div class="todo-item ${todo.completed ? 'completed' : ''} ${hasSubtasks ? 'has-subtasks' : ''}" data-id="${todo.id}">
                <input type="checkbox" class="todo-checkbox" ${todo.completed ? 'checked' : ''}>
                <div class="todo-content">
                    <div class="todo-text">${this.escapeHtml(todo.task)}</div>
                    <div class="todo-meta">
                        <span class="priority ${todo.priority}">${todo.priority}</span>
                        <span class="date">Created: ${createdDate}</span>
                        ${completedDate ? `<span class="date">Completed: ${completedDate}</span>` : ''}
                        ${hasSubtasks ? `<span class="subtask-count">${completedSubtasks}/${totalSubtasks} subtasks</span>` : ''}
                    </div>
                    ${hasSubtasks ? `
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: ${progress}%"></div>
                        </div>
                    ` : ''}
                </div>
                <div class="todo-actions">
                    ${!todo.parent_id ? `<button class="todo-btn add-subtask" title="Add subtask" data-parent-id="${todo.id}">
                        <i class="fas fa-plus"></i>
                    </button>` : ''}
                    <button class="todo-btn delete" title="Delete task">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
            </div>
            ${hasSubtasks ? `
                <div class="subtasks-container">
                    ${subtasksHTML}
                </div>
            ` : ''}
        `;
    }

    createSubtaskHTML(subtask) {
        const createdDate = new Date(subtask.created_at).toLocaleDateString();
        const completedDate = subtask.completed_at ? 
            new Date(subtask.completed_at).toLocaleDateString() : null;

        return `
            <div class="todo-item subtask ${subtask.completed ? 'completed' : ''}" data-id="${subtask.id}">
                <input type="checkbox" class="todo-checkbox" ${subtask.completed ? 'checked' : ''}>
                <div class="todo-content">
                    <div class="todo-text">${this.escapeHtml(subtask.task)}</div>
                    <div class="todo-meta">
                        <span class="priority ${subtask.priority}">${subtask.priority}</span>
                        <span class="date">Created: ${createdDate}</span>
                        ${completedDate ? `<span class="date">Completed: ${completedDate}</span>` : ''}
                    </div>
                </div>
                <div class="todo-actions">
                    <button class="todo-btn delete" title="Delete subtask">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
            </div>
        `;
    }

    bindTodoEvents() {
        // Checkbox events
        document.querySelectorAll('.todo-checkbox').forEach(checkbox => {
            checkbox.addEventListener('change', async (e) => {
                const todoItem = e.target.closest('.todo-item');
                const todoId = parseInt(todoItem.dataset.id);
                const isCompleted = e.target.checked;
                
                await this.toggleTodo(todoId, isCompleted);
            });
        });

        // Delete button events
        document.querySelectorAll('.todo-btn.delete').forEach(btn => {
            btn.addEventListener('click', async (e) => {
                const todoItem = e.target.closest('.todo-item');
                const todoId = parseInt(todoItem.dataset.id);
                
                const todo = this.todos.find(t => t.id === todoId);
                const isSubtask = todo && todo.parent_id;
                const message = isSubtask ? 
                    'Are you sure you want to delete this subtask?' : 
                    'Are you sure you want to delete this task and all its subtasks?';
                
                if (confirm(message)) {
                    await this.deleteTodo(todoId);
                }
            });
        });

        // Add subtask button events
        document.querySelectorAll('.todo-btn.add-subtask').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const parentId = parseInt(e.target.closest('[data-parent-id]').dataset.parentId);
                this.openSubtaskModal(parentId);
            });
        });
    }

    async toggleTodo(todoId, isCompleted) {
        try {
            const endpoint = isCompleted ? 
                `/api/todos/${todoId}/complete` : 
                `/api/todos/${todoId}/uncomplete`;
            
            const response = await fetch(endpoint, { method: 'PUT' });
            
            if (response.ok) {
                const result = await response.json();
                
                // Find the todo to provide more specific feedback
                const todo = this.todos.find(t => t.id === todoId);
                const isSubtask = todo && todo.parent_id;
                const hasSubtasks = todo && this.todos.some(t => t.parent_id === todoId);
                
                let message;
                if (isCompleted) {
                    if (isSubtask) {
                        message = 'Subtask completed!';
                    } else if (hasSubtasks) {
                        const incompleteSubtasks = this.todos.filter(t => 
                            t.parent_id === todoId && !t.completed
                        ).length;
                        if (incompleteSubtasks > 0) {
                            message = `Task completed! Auto-completed ${incompleteSubtasks} remaining subtasks.`;
                        } else {
                            message = 'Task completed!';
                        }
                    } else {
                        message = 'Task completed!';
                    }
                } else {
                    if (isSubtask) {
                        message = 'Subtask marked as pending';
                    } else {
                        message = 'Task marked as pending';
                    }
                }
                
                this.showToast(message, 'success');
                this.loadTodos();
                this.loadStats();
            } else {
                const error = await response.json();
                this.showToast(error.error || 'Failed to update task', 'error');
                // Revert checkbox state
                const checkbox = document.querySelector(`[data-id="${todoId}"] .todo-checkbox`);
                if (checkbox) checkbox.checked = !isCompleted;
            }
        } catch (error) {
            this.showToast('Network error occurred', 'error');
            // Revert checkbox state
            const checkbox = document.querySelector(`[data-id="${todoId}"] .todo-checkbox`);
            if (checkbox) checkbox.checked = !isCompleted;
        }
    }

    async deleteTodo(todoId) {
        try {
            const response = await fetch(`/api/todos/${todoId}`, { method: 'DELETE' });
            
            if (response.ok) {
                this.showToast('Task deleted!', 'success');
                this.loadTodos();
                this.loadStats();
            } else {
                const error = await response.json();
                this.showToast(error.error || 'Failed to delete task', 'error');
            }
        } catch (error) {
            this.showToast('Network error occurred', 'error');
        }
    }

    async clearCompleted() {
        const completedCount = this.todos.filter(todo => todo.completed).length;
        
        if (completedCount === 0) {
            this.showToast('No completed tasks to clear', 'warning');
            return;
        }

        if (!confirm(`Are you sure you want to delete all ${completedCount} completed tasks?`)) {
            return;
        }

        try {
            const response = await fetch('/api/clear-completed', { method: 'DELETE' });
            
            if (response.ok) {
                const result = await response.json();
                this.showToast(result.message, 'success');
                this.loadTodos();
                this.loadStats();
            } else {
                this.showToast('Failed to clear completed tasks', 'error');
            }
        } catch (error) {
            this.showToast('Network error occurred', 'error');
        }
    }

    setFilter(filter) {
        this.currentFilter = filter;
        
        // Update active filter button
        document.querySelectorAll('.filter-btn').forEach(btn => {
            btn.classList.remove('active');
        });
        document.querySelector(`[data-filter="${filter}"]`).classList.add('active');
        
        // Re-render todos with new filter
        this.renderTodos();
    }

    updateStats(stats) {
        document.getElementById('totalTasks').textContent = stats.total;
        document.getElementById('completedTasks').textContent = stats.completed;
        document.getElementById('pendingTasks').textContent = stats.pending;
    }

    showToast(message, type = 'success') {
        const toastContainer = document.getElementById('toastContainer');
        
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        toast.innerHTML = `
            <i class="fas ${this.getToastIcon(type)}"></i>
            ${message}
        `;
        
        toastContainer.appendChild(toast);
        
        // Remove toast after 3 seconds
        setTimeout(() => {
            toast.style.animation = 'slideIn 0.3s ease reverse';
            setTimeout(() => {
                if (toast.parentNode) {
                    toast.parentNode.removeChild(toast);
                }
            }, 300);
        }, 3000);
    }

    getToastIcon(type) {
        switch (type) {
            case 'success': return 'fa-check-circle';
            case 'error': return 'fa-exclamation-circle';
            case 'warning': return 'fa-exclamation-triangle';
            default: return 'fa-info-circle';
        }
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    async addSubtask() {
        const subtaskInput = document.getElementById('subtaskInput');
        const subtaskPriority = document.getElementById('subtaskPriority');
        
        const task = subtaskInput.value.trim();
        const priority = subtaskPriority.value;

        if (!task) {
            this.showToast('Please enter a subtask!', 'error');
            return;
        }

        if (!this.currentParentId) {
            this.showToast('No parent task selected!', 'error');
            return;
        }

        try {
            const response = await fetch('/api/todos', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ 
                    task, 
                    priority, 
                    parent_id: this.currentParentId 
                })
            });

            if (response.ok) {
                this.showToast('Subtask added successfully!', 'success');
                this.closeSubtaskModal();
                this.loadTodos();
                this.loadStats();
            } else {
                const error = await response.json();
                this.showToast(error.error || 'Failed to add subtask', 'error');
            }
        } catch (error) {
            this.showToast('Network error occurred', 'error');
        }
    }

    openSubtaskModal(parentId) {
        this.currentParentId = parentId;
        const parentTodo = this.todos.find(todo => todo.id === parentId);
        
        if (parentTodo) {
            document.querySelector('#subtaskModal h3').innerHTML = 
                `<i class="fas fa-plus"></i> Add Subtask to "${parentTodo.task}"`;
        }
        
        document.getElementById('subtaskInput').value = '';
        document.getElementById('subtaskPriority').value = 'medium';
        document.getElementById('subtaskModal').style.display = 'flex';
        document.getElementById('subtaskInput').focus();
    }

    closeSubtaskModal() {
        document.getElementById('subtaskModal').style.display = 'none';
        this.currentParentId = null;
    }
}

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new TodoApp();
});

// Add some keyboard shortcuts
document.addEventListener('keydown', (e) => {
    // Ctrl/Cmd + Enter to add todo
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        const taskInput = document.getElementById('taskInput');
        if (taskInput.value.trim()) {
            document.getElementById('addTodoForm').dispatchEvent(new Event('submit'));
        }
    }
    
    // Focus on input with Ctrl/Cmd + /
    if ((e.ctrlKey || e.metaKey) && e.key === '/') {
        e.preventDefault();
        document.getElementById('taskInput').focus();
    }
});
