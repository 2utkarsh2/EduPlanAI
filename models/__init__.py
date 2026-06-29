from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()

from .document import KnowledgeDocument
from .lesson import Lesson, LessonVersion
from .template import TeachingTemplate
from .user import User

__all__ = [
    "db",
    "KnowledgeDocument",
    "Lesson",
    "LessonVersion",
    "TeachingTemplate",
    "User",
]
