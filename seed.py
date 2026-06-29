from app import create_app
from models import User, db


app = create_app()

with app.app_context():
    if not User.query.filter_by(email="teacher@example.com").first():
        db.session.add(User(name="Demo Teacher", email="teacher@example.com", role="teacher"))
        db.session.commit()
    print("Seed complete.")
