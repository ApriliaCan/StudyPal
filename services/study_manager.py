
from models.study_session import StudySession
from utils.helpers import read_json, write_json, generate_id, current_datetime
from datetime import date


class StudyManager:

    FILE_NAME = "sessions.json"

    def get_all_sessions(self):
        return read_json(self.FILE_NAME)

    def add_session(self, duration_minutes, session_type="Focus",
                    task_id=None):

        sessions = self.get_all_sessions()

        session = StudySession(
            duration_minutes=duration_minutes,
            session_type=session_type,
            task_id=task_id,
            session_id=generate_id(),
            created_at=current_datetime()
        )

        sessions.append(session.to_dict())
        write_json(self.FILE_NAME, sessions)

        return session.to_dict()

    def get_statistics(self):
        sessions = self.get_all_sessions()
        today = date.today().isoformat()

        focus_sessions = [
            s for s in sessions if s["session_type"] == "Focus"
        ]

        today_sessions = [
            s for s in focus_sessions
            if s["created_at"].startswith(today)
        ]

        total_minutes = sum(
            s["duration_minutes"] for s in focus_sessions
        )

        today_minutes = sum(
            s["duration_minutes"] for s in today_sessions
        )

        return {
            "total_sessions": len(focus_sessions),
            "total_minutes": total_minutes,
            "today_minutes": today_minutes
        }
