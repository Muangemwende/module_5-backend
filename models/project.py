from models import db


class Project(db.Model):
    __tablename__ = "projects"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    deadline = db.Column(db.Date)
    status = db.Column(db.String(50), default="Not Started")

    tasks = db.relationship(
        "Task",
        back_populates="project",
        cascade="all, delete-orphan"
    )

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "deadline": str(self.deadline) if self.deadline else None,
            "status": self.status
        }

    def __repr__(self):
        return f"<Project {self.title}>"