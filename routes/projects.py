from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from models import db
from models.project import Project

project_bp = Blueprint("projects", __name__)


@project_bp.route("/projects", methods=["GET"])
@jwt_required()
def get_projects():
    projects = Project.query.all()
    return jsonify([project.to_dict() for project in projects])


@project_bp.route("/projects/<int:id>", methods=["GET"])
@jwt_required()
def get_project(id):
    project = Project.query.get_or_404(id)
    return jsonify(project.to_dict())


@project_bp.route("/projects", methods=["POST"])
@jwt_required()
def create_project():
    data = request.get_json()

    project = Project(
        title=data["title"],
        description=data.get("description"),
        deadline=data.get("deadline"),
        status=data.get("status", "Not Started")
    )

    db.session.add(project)
    db.session.commit()

    return jsonify({
        "message": "Project created successfully",
        "project": project.to_dict()
    }), 201


@project_bp.route("/projects/<int:id>", methods=["PUT"])
@jwt_required()
def update_project(id):
    project = Project.query.get_or_404(id)

    data = request.get_json()

    project.title = data.get("title", project.title)
    project.description = data.get("description", project.description)
    project.deadline = data.get("deadline", project.deadline)
    project.status = data.get("status", project.status)

    db.session.commit()

    return jsonify({
        "message": "Project updated successfully",
        "project": project.to_dict()
    })


@project_bp.route("/projects/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_project(id):
    project = Project.query.get_or_404(id)

    db.session.delete(project)
    db.session.commit()

    return jsonify({
        "message": "Project deleted successfully"
    })