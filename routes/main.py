from flask import Blueprint, render_template

from models import Lesson, KnowledgeDocument, TeachingTemplate

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def dashboard():
    lessons = Lesson.query.order_by(Lesson.updated_at.desc()).limit(6).all()
    counts = {
        "lessons": Lesson.query.count(),
        "documents": KnowledgeDocument.query.count(),
        "templates": TeachingTemplate.query.count(),
    }
    return render_template("dashboard.html", lessons=lessons, counts=counts)
