from datetime import datetime

from . import db


class KnowledgeDocument(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    filename = db.Column(db.String(255), nullable=False)
    category = db.Column(db.String(120), nullable=False)
    board = db.Column(db.String(80), nullable=True)
    subject = db.Column(db.String(120), nullable=True)
    indexed = db.Column(db.Boolean, default=False, nullable=False)
    chunk_count = db.Column(db.Integer, default=0, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
