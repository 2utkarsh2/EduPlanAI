import json

from flask import Blueprint, redirect, render_template, request, url_for

from models import Lesson, db
from services.lesson_service import LessonService

lesson_bp = Blueprint("lesson", __name__)


@lesson_bp.route("/")
def index():
    lessons = Lesson.query.order_by(Lesson.updated_at.desc()).all()
    return render_template("lessons/index.html", lessons=lessons)


@lesson_bp.route("/new", methods=["GET", "POST"])
def new():
    if request.method == "POST":
        form_data = request.form.to_dict()
        lesson = LessonService().create_lesson(form_data)
        return redirect(url_for("lesson.detail", lesson_id=lesson.id))
    return render_template("lessons/new.html")


@lesson_bp.route("/<int:lesson_id>")
def detail(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    return render_template("lessons/detail.html", lesson=lesson)


@lesson_bp.route("/<int:lesson_id>/edit", methods=["POST"])
def edit(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    content = json.loads(request.form["content"])
    LessonService().update_lesson_content(lesson, content)
    return redirect(url_for("lesson.detail", lesson_id=lesson.id))


@lesson_bp.route("/<int:lesson_id>/regenerate/<section>", methods=["POST"])
def regenerate(lesson_id, section):
    lesson = Lesson.query.get_or_404(lesson_id)
    LessonService().regenerate_section(lesson, section)
    return redirect(url_for("lesson.detail", lesson_id=lesson.id))


@lesson_bp.route("/<int:lesson_id>/restore/<int:version_id>", methods=["POST"])
def restore(lesson_id, version_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    LessonService().restore_version(lesson, version_id)
    return redirect(url_for("lesson.detail", lesson_id=lesson.id))


@lesson_bp.route("/<int:lesson_id>/delete", methods=["POST"])
def delete(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    db.session.delete(lesson)
    db.session.commit()
    return redirect(url_for("lesson.index"))
