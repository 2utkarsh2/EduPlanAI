from copy import deepcopy


class LessonGenerator:
    BLOOM_LEVELS = ["Remember", "Understand", "Apply", "Analyze", "Evaluate", "Create"]

    def __init__(self, gemini_service=None, prompt_service=None):
        self.gemini_service = gemini_service
        self.prompt_service = prompt_service

    def generate(self, form_data, rules, evidence):
        if self.gemini_service and self.prompt_service and self.gemini_service.enabled:
            prompt = self.prompt_service.lesson_prompt(form_data, rules, evidence)
            generated = self.gemini_service.generate_json(prompt)
            if generated:
                return generated
        return self._fallback_lesson(form_data, rules, evidence)

    def regenerate_section(self, lesson, section, form_data, rules, evidence):
        updated = deepcopy(lesson)
        replacement = self._section_content(section, form_data, rules, evidence)
        updated[section] = replacement
        return updated

    def _fallback_lesson(self, form_data, rules, evidence):
        topic = form_data.get("topic") or "Selected topic"
        subject = form_data.get("subject") or "Subject"
        grade = form_data.get("grade") or "Class"
        duration = self._int(form_data.get("duration"), 40)
        periods = self._int(form_data.get("periods"), 1)
        constraints = [rule["message"] for rule in rules]

        return {
            "lesson_overview": {
                "title": f"{topic}: curriculum-aligned lesson",
                "subject": subject,
                "class": grade,
                "board": form_data.get("board", "Board"),
                "duration": f"{duration} minutes",
                "periods": periods,
                "teaching_mode": form_data.get("teaching_mode", "classroom"),
                "summary": f"A structured lesson that helps learners understand {topic} through inquiry, guided explanation, practice, and reflection.",
            },
            "learning_objectives": [
                f"Recall key terms and prior ideas related to {topic}.",
                f"Explain the main concepts of {topic} using grade-appropriate language.",
                f"Apply understanding of {topic} to a real classroom or local example.",
                f"Analyze evidence or examples to correct misconceptions about {topic}.",
            ],
            "prerequisite_knowledge": [
                form_data.get("previous_lesson") or "Basic vocabulary and everyday observations connected to the topic.",
                "Ability to participate in pair discussion and record short responses.",
            ],
            "learning_outcomes": [
                f"Students describe the central idea of {topic}.",
                f"Students complete a formative task showing application of {topic}.",
                "Students reflect on one misconception and one real-world connection.",
            ],
            "bloom_mapping": {
                "Remember": [f"Vocabulary quick check on {topic}"],
                "Understand": [f"Think-pair-share explanation of {topic}"],
                "Apply": [f"Use {topic} in a familiar situation"],
                "Analyze": ["Compare examples and non-examples"],
                "Evaluate": ["Justify the best explanation using evidence"],
                "Create": ["Design a mini product, model, question set, or poster"],
            },
            "competency_mapping": {
                "Knowledge competencies": [f"Conceptual vocabulary and facts about {topic}"],
                "Skill competencies": ["Observation, explanation, recording, and questioning"],
                "Application competencies": ["Connecting classroom learning to real-world contexts"],
                "Critical Thinking": ["Distinguishing evidence from assumption"],
                "Communication": ["Explaining reasoning orally and in writing"],
                "Collaboration": ["Role-based group task"],
                "Creativity": ["Creating a summary artifact or solution"],
            },
            "introduction": {
                "hook": f"Begin with a familiar observation, image, object, or question connected to {topic}.",
                "prior_knowledge_prompt": f"What do you already know about {topic}, and where have you seen it?",
            },
            "teaching_strategy": {
                "approach": "Inquiry-led explanation with guided practice, collaboration, and formative assessment.",
                "rule_constraints": constraints,
            },
            "concept_explanation": [
                {"point": "Core idea", "description": f"Explain the central concept of {topic} with simple examples."},
                {"point": "Evidence", "description": "Use observation, text, diagram, or teacher demonstration to support the explanation."},
                {"point": "Misconception repair", "description": "Contrast correct and incorrect examples to clarify understanding."},
            ],
            "class_activities": self._section_content("class_activities", form_data, rules, evidence),
            "collaborative_activity": {
                "name": "Role-based group reasoning",
                "steps": ["Assign roles", "Discuss evidence", "Prepare one shared explanation", "Present in one minute"],
                "bloom_level": "Analyze",
            },
            "hands_on_activity": {
                "name": f"Observe, record, explain: {topic}",
                "materials": form_data.get("teaching_aids") or "Board, notebook, local objects, printed prompt",
                "bloom_level": "Apply",
            },
            "real_world_application": f"Students identify one local, home, community, or current example where {topic} matters.",
            "reflection_questions": [
                f"What changed in your understanding of {topic} today?",
                "Which activity helped you learn best, and why?",
                "What question do you still have?",
            ],
            "assessment": self._section_content("assessment", form_data, rules, evidence),
            "homework": self._section_content("homework", form_data, rules, evidence),
            "extension_activity": "Advanced learners create a short explanation product or investigation question for peers.",
            "teacher_reflection": [
                "Which objective was most successfully achieved?",
                "Which misconception needs reteaching?",
                "How should the next lesson adapt based on assessment evidence?",
            ],
            "resources": [
                "Curriculum learning outcomes",
                "Teacher-created examples",
                "Board or chart paper",
                "Worksheet and assessment prompts",
            ],
            "timeline": self._timeline(duration),
            "common_misconceptions": [
                {"misconception": f"{topic} is only a memorized fact.", "correction": "Use examples and application tasks to build conceptual understanding."},
                {"misconception": "One answer format proves understanding.", "correction": "Allow oral, written, visual, and practical demonstrations."},
            ],
            "differentiated_instruction": {
                "support": ["Provide vocabulary cards", "Pair with a supportive peer", "Allow oral responses and diagrams"],
                "standard": ["Complete guided practice and assessment set", "Explain reasoning in two or three sentences"],
                "extension": ["Design a challenge question", "Compare the topic with a related concept", "Create a mini teaching aid"],
            },
            "cross_curricular_connections": ["Language: explanation writing", "Mathematics: data or sequencing where relevant", "Art: concept diagram"],
            "digital_resources": self._digital_resources(form_data),
            "worksheet": self._section_content("worksheet", form_data, rules, evidence),
        }

    def _section_content(self, section, form_data, rules, evidence):
        topic = form_data.get("topic") or "the topic"
        if section == "class_activities":
            return [
                {"name": "Entry ticket", "description": f"Students answer one recall question about {topic}.", "bloom_level": "Remember", "minutes": 4},
                {"name": "Guided inquiry", "description": f"Students inspect an example and infer the main idea of {topic}.", "bloom_level": "Understand", "minutes": 10},
                {"name": "Application task", "description": f"Students solve a local or classroom problem using {topic}.", "bloom_level": "Apply", "minutes": 12},
                {"name": "Evidence discussion", "description": "Groups compare answers and justify reasoning.", "bloom_level": "Evaluate", "minutes": 8},
            ]
        if section == "assessment":
            return {
                "items": [
                    {"type": "MCQ", "difficulty": "easy", "question": f"Which statement best describes {topic}?", "answer": "The option that matches the taught concept."},
                    {"type": "Short Answer", "difficulty": "medium", "question": f"Explain {topic} in your own words.", "answer": "A clear concept explanation with one example."},
                    {"type": "Application", "difficulty": "medium", "question": f"Give one real-life example of {topic}.", "answer": "Any valid contextual example."},
                    {"type": "HOT Question", "difficulty": "hard", "question": f"How would you test or verify an idea about {topic}?", "answer": "A reasoned method using evidence."},
                    {"type": "True/False", "difficulty": "easy", "question": f"{topic} can be understood only by memorization.", "answer": "False"},
                    {"type": "Fill in the blanks", "difficulty": "easy", "question": f"The key idea in {topic} is ________.", "answer": "Context-specific concept term"},
                    {"type": "Matching", "difficulty": "medium", "question": "Match vocabulary to meaning.", "answer": "Teacher answer key based on terms used"},
                ],
                "rubric": [
                    {"criteria": "Concept accuracy", "levels": "Beginning / Developing / Proficient / Advanced"},
                    {"criteria": "Evidence and examples", "levels": "Missing / Limited / Relevant / Insightful"},
                    {"criteria": "Communication", "levels": "Unclear / Basic / Clear / Precise"},
                ],
            }
        if section == "worksheet":
            return {
                "practice_questions": [f"Define {topic}.", f"Draw or label a diagram connected to {topic}.", f"Explain one example."],
                "vocabulary": ["key term", "example", "evidence", "application"],
                "reflection": f"Write one thing you understood and one question you still have about {topic}.",
                "diagram_labelling": "Teacher may add a topic-specific diagram before printing.",
                "concept_mapping": f"Create a concept map linking {topic} to examples and outcomes.",
                "word_search": ["TERM", "IDEA", "EVIDENCE"],
                "crossword": "Use vocabulary terms as crossword clues.",
                "creative_tasks": [f"Create a poster or comic explaining {topic}."],
            }
        if section == "homework":
            return {
                "task": f"Interview a family member or observe your surroundings to find one example related to {topic}.",
                "submission": "Short paragraph, sketch, or audio explanation.",
                "bloom_level": "Apply",
            }
        return {"note": f"Regenerated {section} for {topic}.", "evidence_used": [item["source"] for item in evidence[:3]]}

    def _timeline(self, duration):
        if duration < 30:
            return [
                {"phase": "Introduction", "minutes": 4},
                {"phase": "Concept explanation", "minutes": 8},
                {"phase": "Activity", "minutes": 10},
                {"phase": "Assessment and closure", "minutes": max(duration - 22, 4)},
            ]
        return [
            {"phase": "Introduction and prior knowledge", "minutes": 6},
            {"phase": "Inquiry and concept explanation", "minutes": 12},
            {"phase": "Collaborative or hands-on activity", "minutes": 14},
            {"phase": "Assessment", "minutes": 6},
            {"phase": "Reflection and homework", "minutes": max(duration - 38, 2)},
        ]

    def _digital_resources(self, form_data):
        if form_data.get("internet_available") == "yes":
            return ["Teacher-approved video or simulation", "Online quiz or shared document", "Digital exit ticket"]
        return ["Offline slideshow if projector is available", "Printed worksheet", "Board-based diagram"]

    def _int(self, value, default):
        try:
            return int(value)
        except (TypeError, ValueError):
            return default
