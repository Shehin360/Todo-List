# Todo List Application Makefile

# Variables
PYTHON := /Users/shehin/Work_Zone/todolist-app/.venv/bin/python
MAIN_SCRIPT := todo.py
DEMO_SCRIPT := demo.py
TEST_SCRIPT := test_todo.py
WEB_APP := app.py

# Default target
.PHONY: help
help:
	@echo "📝 Todo List Application Commands"
	@echo "=================================="
	@echo "make run-cli       - Run the command-line todo list application"
	@echo "make run-web       - Run the web todo list application"
	@echo "make demo          - Run the demo script"
	@echo "make test          - Run basic tests"
	@echo "make test-subtasks - Run subtask functionality tests"
	@echo "make test-all      - Run all tests"
	@echo "make clean         - Clean up generated files"
	@echo "make setup         - Set up the Python environment"
	@echo "make help          - Show this help message"

# Run the CLI application
.PHONY: run-cli
run-cli:
	@echo "🚀 Starting Todo List CLI Application..."
	$(PYTHON) $(MAIN_SCRIPT)

# Run the web application
.PHONY: run-web
run-web:
	@echo "🌐 Starting Todo List Web Application..."
	@echo "Open your browser to http://localhost:5001"
	$(PYTHON) $(WEB_APP)

# Legacy alias for CLI version
.PHONY: run
run: run-cli

# Run the demo
.PHONY: demo
demo:
	@echo "🎯 Running Todo List Demo..."
	$(PYTHON) $(DEMO_SCRIPT)

# Run tests
.PHONY: test
test:
	@echo "🧪 Running Tests..."
	$(PYTHON) $(TEST_SCRIPT)

# Run subtask tests
.PHONY: test-subtasks
test-subtasks:
	@echo "🧪 Running Subtask Tests..."
	$(PYTHON) test_subtasks.py

# Run all tests
.PHONY: test-all
test-all: test test-subtasks
	@echo "🎉 All tests completed!"

# Clean up generated files
.PHONY: clean
clean:
	@echo "🧹 Cleaning up..."
	rm -f todos.json
	rm -f demo_todos.json
	rm -f *.pyc
	rm -rf __pycache__
	@echo "✅ Cleanup complete!"

# Setup Python environment (already done)
.PHONY: setup
setup:
	@echo "🔧 Python environment is already configured"
	@echo "Environment: $(PYTHON)"

# Quick start - run demo then main app
.PHONY: quickstart
quickstart: demo
	@echo ""
	@echo "📋 Demo completed! Now starting the interactive application..."
	@echo "Type 'help' for commands, 'quit' to exit"
	@echo ""
	$(PYTHON) $(MAIN_SCRIPT)
