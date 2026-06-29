from flask import Blueprint, send_file

from exports.export_service import ExportService
from models import Lesson

exports_bp = Blueprint("exports", __name__)


@exports_bp.route("/<int:lesson_id>/<fmt>")
def export_lesson(lesson_id, fmt):
    lesson = Lesson.query.get_or_404(lesson_id)
    path = ExportService().export(lesson, fmt)
    return send_file(path, as_attachment=True)
