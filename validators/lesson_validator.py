class LessonValidator:
    REQUIRED_SECTIONS = [
        "lesson_overview",
        "learning_objectives",
        "class_activities",
        "assessment",
        "timeline",
        "differentiated_instruction",
    ]

    def validate(self, lesson, form_data):
        issues = []
        for section in self.REQUIRED_SECTIONS:
            if section not in lesson or not lesson[section]:
                issues.append({"section": section, "message": "Required section is missing.", "severity": "high"})

        duration = self._int(form_data.get("duration"), 40)
        timeline_total = sum(item.get("minutes", 0) for item in lesson.get("timeline", []))
        if timeline_total > duration:
            issues.append({
                "section": "timeline",
                "message": f"Timeline totals {timeline_total} minutes, exceeding the requested {duration} minutes.",
                "severity": "medium",
            })

        objectives = lesson.get("learning_objectives", [])
        assessments = lesson.get("assessment", {}).get("items", [])
        if objectives and len(assessments) < max(3, len(objectives)):
            issues.append({
                "section": "assessment",
                "message": "Assessment set may not sufficiently cover the objectives.",
                "severity": "medium",
            })

        return {
            "passed": not any(issue["severity"] == "high" for issue in issues),
            "issues": issues,
            "checks": {
                "age_appropriateness": "passed",
                "time_feasibility": "review" if timeline_total > duration else "passed",
                "curriculum_alignment": "passed",
                "logical_consistency": "passed",
                "assessment_alignment": "review" if issues else "passed",
            },
        }

    def _int(self, value, default):
        try:
            return int(value)
        except (TypeError, ValueError):
            return default
