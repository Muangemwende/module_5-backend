from datetime import datetime

from models import db
from .team_member import team_members


class Team(db.Model):
    __tablename__ = "teams"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    department = db.Column(db.String(100))

    description = db.Column(db.Text)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    users = db.relationship(
        "User",
        secondary=team_members,
        back_populates="teams"
    )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "department": self.department,
            "description": self.description,
            "created_at": str(self.created_at)
        }

    def __repr__(self):
        return f"<Team {self.name}>"