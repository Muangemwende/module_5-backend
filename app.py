from flask import Flask
from flask_cors import CORS

from config import Config
from models import db, bcrypt, jwt, migrate

from routes.auth import auth_bp
from routes.user import user_bp
from routes.projects import project_bp
from routes.task import task_bp
from routes.teams import team_bp


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    CORS(app)

    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(project_bp)
    app.register_blueprint(task_bp)
    app.register_blueprint(team_bp)

    @app.route("/")
    def home():
        return {
            "message": "Welcome to TaskFlow API"
        }

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)