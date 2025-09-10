from flask import Blueprint, request
from models import db, Task
from utils import make_response, error_response

api = Blueprint("api", __name__)


@api.route("/tasks", methods=["GET"])
def list_tasks():
    completed = request.args.get("completed")
    q = Task.query
    if completed is not None:
        q = q.filter_by_completed(completed.lower() == "true")
    tasks = q.order_by(Task.created_at.desc()).all()
    return make_response([t.to_dict() for t in tasks])


@api.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json(force=True, silent=True)
    if not data or not data.get("title"):
        return error_response("title is required", 400)
    task = Task(title=data["title"], description=data.get("description"))
    db.session.add(task)
    db.session.commit()
    return make_response(task.to_dict(), 201)


@api.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return error_response("Task not found", 404)
    return make_response(task.to_dict())


@api.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return error_response("Task not found", 404)
    data = request.get_json(force=True, silent=True) or {}
    task.title = data.get("title", task.title)
    task.description = data.get("description", task.description)
    task.completed = data.get("completed", task.completed)
    db.session.commit()
    return make_response(task.to_dict())


@api.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return error_response("Task not found", 404)
    db.session.delete(task)
    db.session.commit()
    return make_response("", 204)