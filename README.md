# TaskFlow Backend

## Description

TaskFlow is a Flask REST API that powers the TaskFlow project management application. It provides authentication, user management, project management, task management, and team management.

## Features

- User Registration
- User Login (JWT Authentication)
- Password Reset
- CRUD Operations for Users
- CRUD Operations for Projects
- CRUD Operations for Tasks
- CRUD Operations for Teams
- SQLite Database
- Flask-Migrate Support

## Technologies Used

- Python
- Flask
- Flask SQLAlchemy
- Flask JWT Extended
- Flask Migrate
- Flask Bcrypt
- SQLite

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd module_5-backend
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run migrations:

```bash
flask --app app db upgrade
```

Run the server:

```bash
python app.py
```

## API Endpoints

### Authentication

- POST /register
- POST /login
- POST /forgot-password
- PUT /reset-password

### Users

- GET /users
- GET /users/<id>
- PUT /users/<id>
- DELETE /users/<id>

### Projects

- GET /projects
- POST /projects
- PUT /projects/<id>
- DELETE /projects/<id>

### Tasks

- GET /tasks
- POST /tasks
- PUT /tasks/<id>
- DELETE /tasks/<id>

### Teams

- GET /teams
- POST /teams
- PUT /teams/<id>
- DELETE /teams/<id>

## Author

TaskFlow Team