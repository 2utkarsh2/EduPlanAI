from datetime import datetime

from . import db


class Lesson(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    subject = db.Column(db.String(120), nullable=False)
    grade = db.Column(db.String(40), nullable=False)
    board = db.Column(db.String(80), nullable=False)
    topic = db.Column(db.String(255), nullable=False)
    language = db.Column(db.String(80), nullable=False, default="English")
    status = db.Column(db.String(40), nullable=False, default="draft")
    input_payload = db.Column(db.JSON, nullable=False)
    current_content = db.Column(db.JSON, nullable=False)
    compliance = db.Column(db.JSON, nullable=False)
    evidence = db.Column(db.JSON, nullable=False)
    validation_report = db.Column(db.JSON, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    versions = db.relationship(
        "LessonVersion",
        backref="lesson",
        lazy=True,
        cascade="all, delete-orphan",
        order_by="LessonVersion.version_number.desc()",
    )


class LessonVersion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    lesson_id = db.Column(db.Integer, db.ForeignKey("lesson.id"), nullable=False)
    version_number = db.Column(db.Integer, nullable=False)
    change_note = db.Column(db.String(255), nullable=False)
    content = db.Column(db.JSON, nullable=False)
    compliance = db.Column(db.JSON, nullable=False)
    validation_report = db.Column(db.JSON, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
