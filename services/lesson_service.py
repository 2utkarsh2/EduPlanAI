from config import Config
from models import Lesson, LessonVersion, db
from rag import RetrievalService
from rule_engine import EducationalRuleEngine
from services.gemini_service import GeminiService
from services.lesson_generator import LessonGenerator
from services.prompt_service import PromptService
from services.scoring_service import ComplianceScoringService
from validators import LessonValidator


class LessonService:
    def __init__(self):
        self.rules = EducationalRuleEngine()
        self.retrieval = RetrievalService(Config.CHROMA_DIR)
        self.validator = LessonValidator()
        self.scoring = ComplianceScoringService()
        gemini = GeminiService(Config.GEMINI_API_KEY, Config.GEMINI_MODEL)
        prompts = PromptService(Config.BASE_DIR / "prompts") if hasattr(Config, "BASE_DIR") else None
        self.generator = LessonGenerator(gemini, prompts)

    def create_lesson(self, form_data):
        rules = self.rules.apply(form_data)
        evidence = self.retrieval.retrieve(form_data)
        content = self.generator.generate(form_data, rules, evidence)
        validation = self.validator.validate(content, form_data)
        compliance = self.scoring.score(content, evidence, rules)

        lesson = Lesson(
            title=content["lesson_overview"]["title"],
            subject=form_data.get("subject", ""),
            grade=form_data.get("grade", ""),
            board=form_data.get("board", ""),
            topic=form_data.get("topic", ""),
            language=form_data.get("language", "English"),
            input_payload=form_data,
            current_content=content,
            compliance=compliance,
            evidence=evidence,
            validation_report=validation,
        )
        db.session.add(lesson)
        db.session.flush()
        self._add_version(lesson, "Initial generated lesson")
        db.session.commit()
        return lesson

    def update_lesson_content(self, lesson, content):
        lesson.current_content = content
        lesson.validation_report = self.validator.validate(content, lesson.input_payload)
        lesson.compliance = self.scoring.score(content, lesson.evidence, self.rules.apply(lesson.input_payload))
        self._add_version(lesson, "Teacher edited lesson")
        db.session.commit()
        return lesson

    def regenerate_section(self, lesson, section):
        rules = self.rules.apply(lesson.input_payload)
        content = self.generator.regenerate_section(lesson.current_content, section, lesson.input_payload, rules, lesson.evidence)
        lesson.current_content = content
        lesson.validation_report = self.validator.validate(content, lesson.input_payload)
        lesson.compliance = self.scoring.score(content, lesson.evidence, rules)
        self._add_version(lesson, f"Regenerated {section.replace('_', ' ')}")
        db.session.commit()
        return lesson

    def restore_version(self, lesson, version_id):
        version = LessonVersion.query.filter_by(id=version_id, lesson_id=lesson.id).first_or_404()
        lesson.current_content = version.content
        lesson.compliance = version.compliance
        lesson.validation_report = version.validation_report
        self._add_version(lesson, f"Restored version {version.version_number}")
        db.session.commit()
        return lesson

    def _add_version(self, lesson, note):
        latest = LessonVersion.query.filter_by(lesson_id=lesson.id).count()
        version = LessonVersion(
            lesson=lesson,
            version_number=latest + 1,
            change_note=note,
            content=lesson.current_content,
            compliance=lesson.compliance,
            validation_report=lesson.validation_report,
        )
        db.session.add(version)
