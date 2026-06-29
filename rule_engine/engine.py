class EducationalRuleEngine:
    """Applies deterministic classroom constraints before AI generation."""

    def apply(self, form_data):
        grade = self._grade_number(form_data.get("grade"))
        duration = self._int(form_data.get("duration"), 40)
        class_strength = self._int(form_data.get("class_strength"), 35)
        rules = []

        if duration < 30:
            rules.append({
                "code": "SHORT_DURATION",
                "message": "Keep introduction and assessment brief; limit activities to one focused task.",
                "severity": "medium",
            })
        if grade and grade <= 2:
            rules.append({
                "code": "EARLY_PRIMARY",
                "message": "Use concrete examples, simple vocabulary, drawing, oral response, and play-based checks.",
                "severity": "high",
            })
        if grade and grade >= 13:
            rules.append({
                "code": "ADVANCED_DEPTH",
                "message": "Increase conceptual depth, scholarly vocabulary, and independent inquiry.",
                "severity": "medium",
            })
        if form_data.get("projector_available") != "yes":
            rules.append({
                "code": "NO_PROJECTOR",
                "message": "Prefer board work, printed handouts, manipulatives, and discussion over slide-dependent instruction.",
                "severity": "medium",
            })
        if form_data.get("internet_available") != "yes":
            rules.append({
                "code": "NO_INTERNET",
                "message": "Avoid live online tools; use offline resources and teacher-prepared material.",
                "severity": "medium",
            })
        if class_strength > 60:
            rules.append({
                "code": "LARGE_CLASS",
                "message": "Use pair-share, group roles, quick checks, and peer review for manageability.",
                "severity": "high",
            })
        if form_data.get("special_needs"):
            rules.append({
                "code": "SEN_DIFFERENTIATION",
                "message": "Include differentiated access, multimodal instructions, and flexible response options.",
                "severity": "high",
            })
        if form_data.get("teaching_mode") == "online":
            rules.append({
                "code": "ONLINE_MODE",
                "message": "Use digital collaboration, short interaction cycles, and visible formative checks.",
                "severity": "medium",
            })
        if form_data.get("previous_lesson"):
            rules.append({
                "code": "CONTINUITY",
                "message": "Begin from the previous lesson and avoid reteaching already mastered material.",
                "severity": "medium",
            })

        return rules

    def _grade_number(self, value):
        if not value:
            return None
        digits = "".join(ch for ch in str(value) if ch.isdigit())
        return int(digits) if digits else None

    def _int(self, value, default):
        try:
            return int(value)
        except (TypeError, ValueError):
            return default
