from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token

from models import db
from models.user import User

auth_bp = Blueprint("auth", __name__)


# -----------------------------
# Register User
# -----------------------------
@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"message": "Email already exists"}), 400

    if User.query.filter_by(username=data["username"]).first():
        return jsonify({"message": "Username already exists"}), 400

    user = User(
        username=data["username"],
        email=data["email"],
        role=data.get("role", "Member")
    )

    user.set_password(data["password"])

    db.session.add(user)
    db.session.commit()

    return jsonify({
        "message": "User registered successfully",
        "user": user.to_dict()
    }), 201


# -----------------------------
# Login User
# -----------------------------
@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    user = User.query.filter_by(email=data["email"]).first()

    if not user or not user.check_password(data["password"]):
        return jsonify({
            "message": "Invalid email or password"
        }), 401

    access_token = create_access_token(identity=str(user.id))

    return jsonify({
        "message": "Login successful",
        "access_token": access_token,
        "user": user.to_dict()
    }), 200


# -----------------------------
# Forgot Password
# -----------------------------
@auth_bp.route("/forgot-password", methods=["POST"])
def forgot_password():

    data = request.get_json()

    user = User.query.filter_by(email=data["email"]).first()

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    # For this project we return a demo reset token.
    # In production this would be emailed.
    return jsonify({
        "message": "Password reset token generated.",
        "reset_token": str(user.id)
    }), 200


# -----------------------------
# Reset Password
# -----------------------------
@auth_bp.route("/reset-password", methods=["PUT"])
def reset_password():

    data = request.get_json()

    user = User.query.get(data["reset_token"])

    if not user:
        return jsonify({
            "message": "Invalid reset token"
        }), 404

    user.set_password(data["new_password"])

    db.session.commit()

    return jsonify({
        "message": "Password reset successful"
    }), 200