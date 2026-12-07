
class StudySession:
    VALID_TYPES = ("Focus", "Break")

    def __init__(self, duration_minutes, session_type="Focus",
                 task_id=None, session_id=None, created_at=None):

        if not isinstance(duration_minutes, int) or isinstance(duration_minutes, bool) or duration_minutes <= 0:
            raise ValueError("Duration must be a positive integer.")

        if session_type not in self.VALID_TYPES:
            raise ValueError("Invalid session type.")

        self.id = session_id
        self.duration_minutes = duration_minutes
        self.session_type = session_type
        self.task_id = task_id
        self.created_at = created_at

    def to_dict(self):
        return {
            "id": self.id,
            "duration_minutes": self.duration_minutes,
            "session_type": self.session_type,
            "task_id": self.task_id,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            duration_minutes=data["duration_minutes"],
            session_type=data.get("session_type", "Focus"),
            task_id=data.get("task_id"),
            session_id=data.get("id"),
            created_at=data.get("created_at")
        )
