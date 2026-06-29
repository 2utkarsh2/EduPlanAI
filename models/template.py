from datetime import datetime

from . import db


class TeachingTemplate(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), nullable=False)
    template_type = db.Column(db.String(80), nullable=False)
    subject = db.Column(db.String(120), nullable=True)
    content = db.Column(db.JSON, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
