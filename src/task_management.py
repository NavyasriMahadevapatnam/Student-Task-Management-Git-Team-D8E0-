
class TaskManager:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add_task(self, title, description):
        task = {
            "id": self.next_id,
            "title": title,
            "description": description,
            "status": "Pending"
        }
        self.tasks.append(task)
        self.next_id += 1
        print("Task added successfully.")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return

        for task in self.tasks:
            print(task)

    def update_task(self, task_id, title=None, description=None):
        for task in self.tasks:
            if task["id"] == task_id:
                if title:
                    task["title"] = title
                if description:
                    task["description"] = description
                print("Task updated successfully.")
                return

        print("Task not found.")

    def delete_task(self, task_id):
        for task in self.tasks:
            if task["id"] == task_id:
                self.tasks.remove(task)
                print("Task deleted successfully.")
                return

        print("Task not found.")

    def update_status(self, task_id, status):
        if status not in ["Pending", "Completed"]:
            print("Invalid status.")
            return

        for task in self.tasks:
            if task["id"] == task_id:
                task["status"] = status
                print("Status updated successfully.")
                return

        print("Task not found.")


if __name__ == "__main__":
    manager = TaskManager()

    manager.add_task("Complete assignment", "Finish DevOps lab")
    manager.add_task("Study Python", "Practice Python concepts")

    manager.view_tasks()

    manager.update_status(1, "Completed")
    manager.update_task(2, title="Study Advanced Python")
    manager.view_tasks()

    manager.delete_task(1)
    manager.view_tasks()

