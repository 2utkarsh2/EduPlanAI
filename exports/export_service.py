import json
from pathlib import Path

from config import BASE_DIR


class ExportService:
    def __init__(self):
        self.export_dir = BASE_DIR / "instance" / "exports"
        self.export_dir.mkdir(parents=True, exist_ok=True)

    def export(self, lesson, fmt):
        fmt = fmt.lower()
        if fmt == "json":
            return self._json(lesson)
        if fmt == "docx":
            return self._docx(lesson)
        if fmt == "pptx":
            return self._pptx(lesson)
        if fmt == "pdf":
            return self._pdf(lesson)
        raise ValueError("Unsupported export format")

    def _json(self, lesson):
        path = self.export_dir / f"lesson-{lesson.id}.json"
        path.write_text(json.dumps(lesson.current_content, indent=2), encoding="utf-8")
        return path

    def _docx(self, lesson):
        try:
            from docx import Document
        except ImportError as exc:
            raise RuntimeError("python-docx is required for DOCX export. Install requirements.txt first.") from exc
        path = self.export_dir / f"lesson-{lesson.id}.docx"
        doc = Document()
        doc.add_heading(lesson.title, 0)
        for key, value in lesson.current_content.items():
            doc.add_heading(key.replace("_", " ").title(), level=1)
            doc.add_paragraph(json.dumps(value, indent=2))
        doc.save(path)
        return path

    def _pptx(self, lesson):
        try:
            from pptx import Presentation
        except ImportError as exc:
            raise RuntimeError("python-pptx is required for PPTX export. Install requirements.txt first.") from exc
        path = self.export_dir / f"lesson-{lesson.id}.pptx"
        prs = Presentation()
        sections = [
            ("Title", lesson.title),
            ("Objectives", lesson.current_content.get("learning_objectives", [])),
            ("Introduction", lesson.current_content.get("introduction", {})),
            ("Concepts", lesson.current_content.get("concept_explanation", [])),
            ("Activities", lesson.current_content.get("class_activities", [])),
            ("Assessment", lesson.current_content.get("assessment", {})),
            ("Summary", lesson.current_content.get("learning_outcomes", [])),
            ("Homework", lesson.current_content.get("homework", {})),
        ]
        for title, body in sections:
            slide = prs.slides.add_slide(prs.slide_layouts[1])
            slide.shapes.title.text = title
            slide.placeholders[1].text = self._text(body)
        prs.save(path)
        return path

    def _pdf(self, lesson):
        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.pdfgen import canvas
        except ImportError as exc:
            raise RuntimeError("reportlab is required for PDF export. Install requirements.txt first.") from exc
        path = self.export_dir / f"lesson-{lesson.id}.pdf"
        c = canvas.Canvas(str(path), pagesize=A4)
        width, height = A4
        y = height - 50
        c.setFont("Helvetica-Bold", 15)
        c.drawString(40, y, lesson.title[:90])
        y -= 30
        c.setFont("Helvetica", 9)
        for key, value in lesson.current_content.items():
            if y < 80:
                c.showPage()
                y = height - 50
                c.setFont("Helvetica", 9)
            c.setFont("Helvetica-Bold", 11)
            c.drawString(40, y, key.replace("_", " ").title()[:80])
            y -= 16
            c.setFont("Helvetica", 8)
            for line in self._text(value).splitlines()[:12]:
                c.drawString(50, y, line[:115])
                y -= 11
                if y < 80:
                    break
            y -= 8
        c.save()
        return path

    def _text(self, value):
        if isinstance(value, str):
            return value
        return json.dumps(value, indent=2)
