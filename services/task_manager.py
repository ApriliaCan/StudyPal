
from models.task import Task
from utils.helpers import read_json, write_json, generate_id, current_datetime


class TaskManager:

    FILE_NAME = "tasks.json"

    def get_all_tasks(self):
        return read_json(self.FILE_NAME)

    def add_task(self, title, description="", deadline=None,
                 priority="Medium"):

        tasks = self.get_all_tasks()

        task = Task(
            title=title,
            description=description,
            deadline=deadline,
            priority=priority,
            task_id=generate_id(),
            created_at=current_datetime()
        )

        tasks.append(task.to_dict())
        write_json(self.FILE_NAME, tasks)

        return task.to_dict()

    def delete_task(self, task_id):
        tasks = self.get_all_tasks()
        updated_tasks = [task for task in tasks if task["id"] != task_id]

        if len(tasks) == len(updated_tasks):
            return False

        write_json(self.FILE_NAME, updated_tasks)
        return True

    def complete_task(self, task_id):
        tasks = self.get_all_tasks()

        for task in tasks:
            if task["id"] == task_id:
                task["completed"] = True
                write_json(self.FILE_NAME, tasks)
                return task

        return None

    def update_task(self, task_id, data):
        tasks = self.get_all_tasks()

        for task in tasks:
            if task["id"] == task_id:
                updated = Task.from_dict(task)

                for key in ("title", "description", "deadline", "priority"):
                    if key in data:
                        setattr(updated, key, data[key])

                validated = Task(
                    title=updated.title,
                    description=updated.description,
                    deadline=updated.deadline,
                    priority=updated.priority,
                    task_id=updated.id,
                    completed=updated.completed,
                    created_at=updated.created_at
                )

                task.update(validated.to_dict())
                write_json(self.FILE_NAME, tasks)
                return task

        return None
