from datetime import datetime

from models import db, bcrypt
from .team_member import team_members


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(100), nullable=False, unique=True)

    email = db.Column(db.String(120), nullable=False, unique=True)

    password_hash = db.Column(db.String(255), nullable=False)

    role = db.Column(db.String(50), default="member")

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # One-to-Many: One user can have many tasks
    tasks = db.relationship(
        "Task",
        back_populates="user",
        cascade="all, delete-orphan"
    )

    # Many-to-Many: Users can belong to multiple teams
    teams = db.relationship(
        "Team",
        secondary=team_members,
        back_populates="users"
    )

    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(password).decode("utf-8")

    def check_password(self, password):
        return bcrypt.check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "role": self.role,
            "created_at": self.created_at
        }

    def __repr__(self):
        return f"<User {self.username}>"