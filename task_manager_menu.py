"""Task Manager Menu Interface"""

import sys
from pathlib import Path
from src.task_manager import TaskManager


def main():
    """Main task manager menu"""
    task_file = Path("tasks.json")
    manager = TaskManager(str(task_file))

    while True:
        manager.tasks = manager.load_tasks()  # Reload tasks each time
        print("\n" + "="*40)
        print("===== TASK MANAGER MENU =====")
        print("="*40)
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")
        print("="*40)
        
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            title = input("Enter task title: ").strip()
            description = input("Enter task description (optional): ").strip()
            if title:
                task = manager.add_task(title, description)
                print(f"✓ Task added: {task['title']} (ID: {task['id']})")
            else:
                print("✗ Task title cannot be empty.")

        elif choice == "2":
            tasks = manager.list_tasks()
            print(f"\nTotal tasks: {len(tasks)}")
            if not tasks:
                print("No tasks found.")
            else:
                print("--- Your Tasks ---")
                for task in tasks:
                    status = "[DONE]" if task["completed"] else "[TODO]"
                    print(status + " ID: " + str(task['id']) + " - " + task['title'])
                    if task.get("description"):
                        print("      Description: " + task['description'])

        elif choice == "3":
            try:
                task_id = int(input("Enter task ID to complete: ").strip())
                task = manager.complete_task(task_id)
                if task:
                    print(f"✓ Task marked as completed: {task['title']}")
                else:
                    print("✗ Task not found.")
            except ValueError:
                print("✗ Invalid task ID. Please enter a number.")

        elif choice == "4":
            try:
                task_id = int(input("Enter task ID to delete: ").strip())
                if manager.delete_task(task_id):
                    print(f"✓ Task deleted (ID: {task_id})")
                else:
                    print("✗ Task not found.")
            except ValueError:
                print("✗ Invalid task ID. Please enter a number.")

        elif choice == "5":
            print("\nGoodbye!")
            sys.exit(0)

        else:
            print("✗ Invalid option. Please select 1-5.")


if __name__ == "__main__":
    main()
