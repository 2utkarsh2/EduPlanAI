from flask import Flask

from config import Config
from models import db
from routes.admin import admin_bp
from routes.analytics import analytics_bp
from routes.exports import exports_bp
from routes.lesson import lesson_bp
from routes.main import main_bp
from routes.templates import templates_bp


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    app.config["UPLOAD_FOLDER"].mkdir(parents=True, exist_ok=True)
    app.config["CHROMA_DIR"].mkdir(parents=True, exist_ok=True)

    db.init_app(app)

    app.register_blueprint(main_bp)
    app.register_blueprint(lesson_bp, url_prefix="/lessons")
    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(exports_bp, url_prefix="/exports")
    app.register_blueprint(analytics_bp, url_prefix="/analytics")
    app.register_blueprint(templates_bp, url_prefix="/templates")

    with app.app_context():
        db.create_all()

    return app
