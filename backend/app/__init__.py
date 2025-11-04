import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from dotenv import load_dotenv

db = SQLAlchemy()
bcrypt = Bcrypt()

def create_app():
    load_dotenv()
    app = Flask(__name__, instance_relative_config=True)

    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "change-me")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # ensure instance folder exists (this will be '<repo>/backend/instance')
    os.makedirs(app.instance_path, exist_ok=True)

    # If DATABASE_URL is provided and not SQLite, use it as-is.
    env_uri = os.getenv("DATABASE_URL", "").strip()

    if env_uri.startswith("sqlite:///"):
        # If someone gave a relative sqlite path, keep it but make it absolute
        rel = env_uri.replace("sqlite:///", "", 1)
        abs_sqlite_path = os.path.abspath(os.path.join(app.root_path, "..", rel))
        app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{abs_sqlite_path}"
    elif env_uri:
        # e.g., mysql/postgres URIs
        app.config["SQLALCHEMY_DATABASE_URI"] = env_uri
    else:
        # Default: put DB inside the instance folder
        abs_sqlite_path = os.path.join(app.instance_path, "app.db")
        app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{abs_sqlite_path}"

    db.init_app(app)
    bcrypt.init_app(app)

    from .models import User, LoginLog
    with app.app_context():
        db.create_all()

    from .routes import bp as core_bp
    app.register_blueprint(core_bp)

    return app
