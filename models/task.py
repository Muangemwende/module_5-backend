from models import db


class Task(db.Model):
    __tablename__ = "tasks"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(100), nullable=False)

    description = db.Column(db.Text)

    priority = db.Column(db.String(50))

    status = db.Column(db.String(50), default="Pending")

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))

    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"))

    user = db.relationship(
        "User",
        back_populates="tasks"
    )

    project = db.relationship(
        "Project",
        back_populates="tasks"
    )

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "status": self.status,
            "user_id": self.user_id,
            "project_id": self.project_id
        }

    def __repr__(self):
        return f"<Task {self.title}>"