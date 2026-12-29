class TaskAssignment:
    def __init__(self):
        self.assignments = []
        self.next_id = 1

    def assign_task(self, task_name, student_name, priority="Medium"):
        if priority not in ["High", "Medium", "Low"]:
            print("Invalid priority.")
            return

        assignment = {
            "id": self.next_id,
            "task_name": task_name,
            "student_name": student_name,
            "priority": priority
        }

        self.assignments.append(assignment)
        self.next_id += 1
        print("Task assigned successfully.")

    def view_assignments(self):
        if not self.assignments:
            print("No assignments available.")
            return

        for assignment in self.assignments:
            print(assignment)

    
def update_priority(self, assignment_id, priority):
    if priority not in ["High", "Medium", "Low"]:
        print("Invalid priority. Choose High, Medium or Low.")
        return

    for assignment in self.assignments:
        if assignment["id"] == assignment_id:
            old_priority = assignment["priority"]
            assignment["priority"] = priority

            print(
                f"Priority updated from {old_priority} "
                f"to {priority} successfully."
            )
            return

    print(f"Assignment ID {assignment_id} not found.")


if __name__ == "__main__":
    assignment_manager = TaskAssignment()

    assignment_manager.assign_task(
        "Complete DevOps Assignment",
        "Student 1",
        "High"
    )

    assignment_manager.assign_task(
        "Prepare Python Notes",
        "Student 2",
        "Medium"
    )

    assignment_manager.view_assignments()

    assignment_manager.update_priority(1, "Low")
    assignment_manager.view_assignments()

class TaskAssignment:
    def __init__(self):
        self.assignments = []
        self.next_id = 1

    def assign_task(self, task_name, student_name, priority="Medium"):
        if priority not in ["High", "Medium", "Low"]:
            print("Invalid priority.")
            return

        assignment = {
            "id": self.next_id,
            "task_name": task_name,
            "student_name": student_name,
            "priority": priority
        }

        self.assignments.append(assignment)
        self.next_id += 1
        print("Task assigned successfully.")

    def view_assignments(self):
        if not self.assignments:
            print("No assignments available.")
            return

        for assignment in self.assignments:
            print(assignment)

    
    def update_priority(self, assignment_id, priority):
        if priority not in ["High", "Medium", "Low"]:
         print("Invalid priority. Choose High, Medium or Low.")
         return

        for assignment in self.assignments:
            if assignment["id"] == assignment_id:
                old_priority = assignment["priority"]
            assignment["priority"] = priority

            print(
                f"Priority updated from {old_priority} "
                f"to {priority} successfully."
            )
            return

        print(f"Assignment ID {assignment_id} not found.")


if __name__ == "__main__":
    assignment_manager = TaskAssignment()

    assignment_manager.assign_task(
        "Complete DevOps Assignment",
        "Student 1",
        "High"
    )

    assignment_manager.assign_task(
        "Prepare Python Notes",
        "Student 2",
        "Medium"
    )

    assignment_manager.view_assignments()

    assignment_manager.update_priority(1, "Low")
    assignment_manager.view_assignments()

