from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from models import db
from models.team import Team

team_bp = Blueprint("teams", __name__)


@team_bp.route("/teams", methods=["GET"])
@jwt_required()
def get_teams():
    teams = Team.query.all()
    return jsonify([team.to_dict() for team in teams])


@team_bp.route("/teams/<int:id>", methods=["GET"])
@jwt_required()
def get_team(id):
    team = Team.query.get_or_404(id)
    return jsonify(team.to_dict())


@team_bp.route("/teams", methods=["POST"])
@jwt_required()
def create_team():
    data = request.get_json()

    team = Team(
        name=data["name"],
        department=data.get("department"),
        description=data.get("description")
    )

    db.session.add(team)
    db.session.commit()

    return jsonify({
        "message": "Team created successfully",
        "team": team.to_dict()
    }), 201


@team_bp.route("/teams/<int:id>", methods=["PUT"])
@jwt_required()
def update_team(id):
    team = Team.query.get_or_404(id)

    data = request.get_json()

    team.name = data.get("name", team.name)
    team.department = data.get("department", team.department)
    team.description = data.get("description", team.description)

    db.session.commit()

    return jsonify({
        "message": "Team updated successfully",
        "team": team.to_dict()
    })


@team_bp.route("/teams/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_team(id):
    team = Team.query.get_or_404(id)

    db.session.delete(team)
    db.session.commit()

    return jsonify({
        "message": "Team deleted successfully"
    })