from app import app
from models import db
from models.user import User
from models.project import Project
from models.task import Task
from models.team import Team


with app.app_context():

    # Clear existing data
    Task.query.delete()
    Project.query.delete()
    User.query.delete()
    Team.query.delete()

    # Create Users
    user1 = User(
        username="janette",
        email="janette@example.com",
        role="Admin"
    )
    user1.set_password("password123")

    user2 = User(
        username="brian",
        email="brian@example.com",
        role="Member"
    )
    user2.set_password("password123")

    db.session.add_all([user1, user2])
    db.session.commit()

    # Create Projects
    project1 = Project(
        title="TaskFlow Backend",
        description="Develop the Flask REST API",
        status="In Progress"
    )

    project2 = Project(
        title="TaskFlow Frontend",
        description="Develop the React frontend",
        status="Not Started"
    )

    db.session.add_all([project1, project2])
    db.session.commit()

    # Create Teams
    team1 = Team(
        name="Backend Team",
        department="Development",
        description="Handles the backend API"
    )

    team2 = Team(
        name="Frontend Team",
        department="Development",
        description="Handles the React frontend"
    )

    db.session.add_all([team1, team2])
    db.session.commit()

    # Assign Users to Teams
    team1.users.append(user1)
    team2.users.append(user2)

    db.session.commit()

    # Create Tasks
    task1 = Task(
        title="Build Authentication",
        description="Implement JWT authentication",
        priority="High",
        status="In Progress",
        user_id=user1.id,
        project_id=project1.id
    )

    task2 = Task(
        title="Design Dashboard",
        description="Create React dashboard",
        priority="Medium",
        status="Pending",
        user_id=user2.id,
        project_id=project2.id
    )

    db.session.add_all([task1, task2])
    db.session.commit()

    print("Database seeded successfully!")