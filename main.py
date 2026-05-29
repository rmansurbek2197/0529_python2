class TodoManager:
    def __init__(self):
        self.tasks = {}

    def add_task(self, task_name, deadline):
        self.tasks[task_name] = deadline
        print(f"Task '{task_name}' added successfully.")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
        else:
            for task, deadline in self.tasks.items():
                print(f"Task: {task}, Deadline: {deadline}")

    def delete_task(self, task_name):
        if task_name in self.tasks:
            del self.tasks[task_name]
            print(f"Task '{task_name}' deleted successfully.")
        else:
            print(f"Task '{task_name}' not found.")

    def update_task(self, task_name, new_task_name, new_deadline):
        if task_name in self.tasks:
            del self.tasks[task_name]
            self.tasks[new_task_name] = new_deadline
            print(f"Task '{task_name}' updated successfully.")
        else:
            print(f"Task '{task_name}' not found.")

def main():
    manager = TodoManager()
    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Update Task")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            task_name = input("Enter task name: ")
            deadline = input("Enter deadline: ")
            manager.add_task(task_name, deadline)
        elif choice == "2":
            manager.view_tasks()
        elif choice == "3":
            task_name = input("Enter task name: ")
            manager.delete_task(task_name)
        elif choice == "4":
            task_name = input("Enter task name: ")
            new_task_name = input("Enter new task name: ")
            new_deadline = input("Enter new deadline: ")
            manager.update_task(task_name, new_task_name, new_deadline)
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please choose a valid option.")

if __name__ == "__main__":
    main()