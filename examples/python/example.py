# Example Python file for testing Claude Code tools
import json
from datetime import datetime
from typing import List, Dict, Any

class TaskManager:
    def __init__(self):
        self.tasks: List[Dict[str, Any]] = []
        self.load_tasks()

    def add_task(self, title: str, description: str = "", priority: str = "medium") -> None:
        """Add a new task to the task list."""
        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "description": description,
            "priority": priority,
            "status": "pending",
            "created_at": datetime.now().isoformat(),
            "completed_at": None
        }
        self.tasks.append(task)
        self.save_tasks()
        print(f"Task '{title}' added successfully!")

    def complete_task(self, task_id: int) -> None:
        """Mark a task as completed."""
        for task in self.tasks:
            if task["id"] == task_id:
                task["status"] = "completed"
                task["completed_at"] = datetime.now().isoformat()
                self.save_tasks()
                print(f"Task '{task['title']}' completed!")
                return
        print(f"Task with ID {task_id} not found.")

    def list_tasks(self, status: str = None) -> None:
        """List all tasks, optionally filtered by status."""
        filtered_tasks = self.tasks if not status else [t for t in self.tasks if t["status"] == status]

        if not filtered_tasks:
            print("No tasks found.")
            return

        print(f"{'ID':<3} {'Title':<20} {'Priority':<10} {'Status':<10}")
        print("-" * 50)
        for task in filtered_tasks:
            print(f"{task['id']:<3} {task['title'][:20]:<20} {task['priority']:<10} {task['status']:<10}")

    def save_tasks(self) -> None:
        """Save tasks to a JSON file."""
        try:
            with open("tasks.json", "w") as f:
                json.dump(self.tasks, f, indent=2)
        except Exception as e:
            print(f"Error saving tasks: {e}")

    def load_tasks(self) -> None:
        """Load tasks from a JSON file."""
        try:
            with open("tasks.json", "r") as f:
                self.tasks = json.load(f)
        except FileNotFoundError:
            self.tasks = []
        except Exception as e:
            print(f"Error loading tasks: {e}")
            self.tasks = []

# Example usage
if __name__ == "__main__":
    tm = TaskManager()
    tm.add_task("Test Claude Code", "Explore file operations", "high")
    tm.add_task("Learn Python", "Practice data structures", "medium")
    tm.list_tasks()
    tm.complete_task(1)
    tm.list_tasks("pending")