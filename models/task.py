
class Task:
    VALID_PRIORITIES = ("Low", "Medium", "High")

    def __init__(self, title, description="", deadline=None,
                 priority="Medium", task_id=None, completed=False,
                 created_at=None):

        if not title or not title.strip():
            raise ValueError("Task title cannot be empty.")

        if priority not in self.VALID_PRIORITIES:
            raise ValueError("Invalid priority.")

        self.id = task_id
        self.title = title.strip()
        self.description = description.strip()
        self.deadline = deadline
        self.priority = priority
        self.completed = completed
        self.created_at = created_at

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "deadline": self.deadline,
            "priority": self.priority,
            "completed": self.completed,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data["title"],
            description=data.get("description", ""),
            deadline=data.get("deadline"),
            priority=data.get("priority", "Medium"),
            task_id=data.get("id"),
            completed=data.get("completed", False),
            created_at=data.get("created_at")
        )
