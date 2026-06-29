from collections import Counter

from flask import Blueprint, render_template

from models import Lesson

analytics_bp = Blueprint("analytics", __name__)


@analytics_bp.route("/")
def dashboard():
    lessons = Lesson.query.all()
    subjects = Counter(lesson.subject for lesson in lessons)
    bloom = Counter()
    activities = Counter()
    for lesson in lessons:
        for level, items in lesson.current_content.get("bloom_mapping", {}).items():
            bloom[level] += len(items)
        for activity in lesson.current_content.get("class_activities", []):
            activities[activity.get("name", "Activity")] += 1
    time_saved = len(lessons) * 90
    return render_template(
        "analytics/dashboard.html",
        lessons=lessons,
        subjects=subjects,
        bloom=bloom,
        activities=activities.most_common(8),
        time_saved=time_saved,
    )
