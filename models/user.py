from datetime import datetime

from . import db


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, default="Demo Teacher")
    email = db.Column(db.String(255), unique=True, nullable=False)
    role = db.Column(db.String(40), nullable=False, default="teacher")
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
