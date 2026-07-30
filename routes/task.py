from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from models import db
from models.task import Task
from models.user import User
from models.project import Project

task_bp = Blueprint("tasks", __name__)


@task_bp.route("/tasks", methods=["GET"])
@jwt_required()
def get_tasks():
    tasks = Task.query.all()
    return jsonify([task.to_dict() for task in tasks])


@task_bp.route("/tasks/<int:id>", methods=["GET"])
@jwt_required()
def get_task(id):
    task = Task.query.get_or_404(id)
    return jsonify(task.to_dict())


@task_bp.route("/tasks", methods=["POST"])
@jwt_required()
def create_task():
    data = request.get_json()

    user = User.query.get(data["user_id"])
    project = Project.query.get(data["project_id"])

    if not user:
        return jsonify({"message": "User not found"}), 404

    if not project:
        return jsonify({"message": "Project not found"}), 404

    task = Task(
        title=data["title"],
        description=data.get("description"),
        priority=data.get("priority", "Medium"),
        status=data.get("status", "Pending"),
        user_id=user.id,
        project_id=project.id
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({
        "message": "Task created successfully",
        "task": task.to_dict()
    }), 201


@task_bp.route("/tasks/<int:id>", methods=["PUT"])
@jwt_required()
def update_task(id):
    task = Task.query.get_or_404(id)

    data = request.get_json()

    task.title = data.get("title", task.title)
    task.description = data.get("description", task.description)
    task.priority = data.get("priority", task.priority)
    task.status = data.get("status", task.status)

    if "user_id" in data:
        task.user_id = data["user_id"]

    if "project_id" in data:
        task.project_id = data["project_id"]

    db.session.commit()

    return jsonify({
        "message": "Task updated successfully",
        "task": task.to_dict()
    })


@task_bp.route("/tasks/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_task(id):
    task = Task.query.get_or_404(id)

    db.session.delete(task)
    db.session.commit()

    return jsonify({
        "message": "Task deleted successfully"
    })