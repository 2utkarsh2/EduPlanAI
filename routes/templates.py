from flask import Blueprint, redirect, render_template, request, url_for

from models import Lesson, TeachingTemplate, db

templates_bp = Blueprint("teaching_templates", __name__)


@templates_bp.route("/")
def index():
    templates = TeachingTemplate.query.order_by(TeachingTemplate.created_at.desc()).all()
    return render_template("templates/index.html", templates=templates)


@templates_bp.route("/save/<int:lesson_id>", methods=["POST"])
def save_from_lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    template = TeachingTemplate(
        name=request.form.get("name") or f"{lesson.topic} template",
        template_type=request.form.get("template_type", "Lesson"),
        subject=lesson.subject,
        content=lesson.current_content,
    )
    db.session.add(template)
    db.session.commit()
    return redirect(url_for("teaching_templates.index"))
