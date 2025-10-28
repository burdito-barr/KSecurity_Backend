from flask import Flask
from .config import Config
from .database.db import db
from flask_migrate import Migrate
from flask_cors import CORS
from flask_jwt_extended import JWTManager

migrate = Migrate()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    from app.models.user import User
    from app.models.camera import Camera
    from app.models.events import Event
    from app.models.log import Log
    from app.models.report import Report
   

    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)

    from .routes.user_route import user_bp
    from .routes.log_route import log_bp
    from .routes.camera_route import cameras_bp
    from .routes.events_route import event_bp
    from .routes.report_route import report_bp

    app.register_blueprint(user_bp)
    app.register_blueprint(log_bp)
    app.register_blueprint(cameras_bp)
    app.register_blueprint(event_bp)
    app.register_blueprint(report_bp)

    CORS(app)
    return app
