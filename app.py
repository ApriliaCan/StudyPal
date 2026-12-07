
from flask import Flask, request, jsonify, render_template
from services.task_manager import TaskManager
from services.study_manager import StudyManager
from utils.helpers import validate_date

app = Flask(__name__)

task_manager = TaskManager()
study_manager = StudyManager()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/tasks")
def tasks_page():
    return render_template("tasks.html")


@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    return jsonify(task_manager.get_all_tasks())


@app.route("/api/tasks", methods=["POST"])
def add_task():
    data = request.get_json(silent=True) or {}

    try:
        title = data.get("title", "")
        description = data.get("description", "")
        deadline = data.get("deadline")
        priority = data.get("priority", "Medium")

        if deadline:
            validate_date(deadline)

        task = task_manager.add_task(
            title, description, deadline, priority
        )

        return jsonify(task), 201

    except (ValueError, TypeError) as error:
        return jsonify({"error": str(error)}), 400


@app.route("/api/tasks/<task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.get_json(silent=True) or {}

    try:
        if "deadline" in data and data["deadline"]:
            validate_date(data["deadline"])

        task = task_manager.update_task(task_id, data)

        if task is None:
            return jsonify({"error": "Task not found"}), 404

        return jsonify(task)

    except (ValueError, TypeError) as error:
        return jsonify({"error": str(error)}), 400


@app.route("/api/tasks/<task_id>/complete", methods=["PATCH"])
def complete_task(task_id):
    task = task_manager.complete_task(task_id)

    if task is None:
        return jsonify({"error": "Task not found"}), 404

    return jsonify(task)


@app.route("/api/tasks/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    deleted = task_manager.delete_task(task_id)

    if not deleted:
        return jsonify({"error": "Task not found"}), 404

    return jsonify({"message": "Task deleted successfully"})


@app.route("/api/sessions", methods=["GET"])
def get_sessions():
    return jsonify(study_manager.get_all_sessions())


@app.route("/api/sessions", methods=["POST"])
def add_session():
    data = request.get_json(silent=True) or {}

    try:
        session = study_manager.add_session(
            duration_minutes=data.get("duration_minutes"),
            session_type=data.get("session_type", "Focus"),
            task_id=data.get("task_id")
        )

        return jsonify(session), 201

    except (ValueError, TypeError) as error:
        return jsonify({"error": str(error)}), 400


@app.route("/api/statistics", methods=["GET"])
def get_statistics():
    tasks = task_manager.get_all_tasks()
    statistics = study_manager.get_statistics()

    statistics["completed_tasks"] = sum(
        1 for task in tasks if task["completed"]
    )

    statistics["pending_tasks"] = sum(
        1 for task in tasks if not task["completed"]
    )

    return jsonify(statistics)


if __name__ == "__main__":
    app.run(debug=True)
