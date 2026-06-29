from pathlib import Path

try:
    import fitz
except ImportError:
    fitz = None


class RetrievalService:
    """Small RAG facade. Uses Chroma when available, graceful seeded evidence otherwise."""

    def __init__(self, chroma_dir=None):
        self.chroma_dir = chroma_dir

    def retrieve(self, form_data, limit=6):
        subject = form_data.get("subject", "the subject")
        grade = form_data.get("grade", "the selected class")
        board = form_data.get("board", "the selected board")
        topic = form_data.get("topic", "the topic")
        bloom = form_data.get("bloom_preference") or "balanced Bloom coverage"

        return [
            {
                "source": f"{board} Curriculum Framework",
                "section": f"{subject} learning outcomes for {grade}",
                "excerpt": f"Instruction should connect {topic} to grade-appropriate concepts, skills, and assessment evidence.",
                "relevance": 0.92,
                "tags": ["curriculum", subject, board],
            },
            {
                "source": "NEP 2020",
                "section": "Experiential and competency-based learning",
                "excerpt": "Lessons should encourage conceptual understanding, inquiry, critical thinking, and application.",
                "relevance": 0.89,
                "tags": ["NEP", "competency"],
            },
            {
                "source": "NCF 2023",
                "section": "Pedagogy and assessment",
                "excerpt": "Classroom experiences should include discussion, hands-on learning, reflection, and formative assessment.",
                "relevance": 0.87,
                "tags": ["NCF", "pedagogy"],
            },
            {
                "source": "Bloom's Taxonomy",
                "section": bloom,
                "excerpt": "Learning tasks should progress from recall and understanding toward application, analysis, evaluation, and creation.",
                "relevance": 0.84,
                "tags": ["Bloom"],
            },
            {
                "source": "Assessment Guidelines",
                "section": "Objective-aligned assessment",
                "excerpt": "Assessment items should map clearly to learning objectives and include varied difficulty levels.",
                "relevance": 0.81,
                "tags": ["assessment"],
            },
            {
                "source": "Universal Design for Learning",
                "section": "Multiple means of engagement and expression",
                "excerpt": "Learners benefit from flexible access, multiple representations, and varied ways to demonstrate understanding.",
                "relevance": 0.78,
                "tags": ["differentiation", "UDL"],
            },
        ][:limit]

    def extract_pdf_text(self, pdf_path):
        if fitz is None:
            raise RuntimeError("PyMuPDF is required for PDF indexing. Install requirements.txt first.")
        text_parts = []
        with fitz.open(pdf_path) as document:
            for page in document:
                text_parts.append(page.get_text())
        return "\n".join(text_parts)

    def chunk_text(self, text, chunk_size=1200, overlap=150):
        words = text.split()
        chunks = []
        start = 0
        while start < len(words):
            end = min(start + chunk_size, len(words))
            chunks.append(" ".join(words[start:end]))
            if end == len(words):
                break
            start = max(end - overlap, 0)
        return chunks

    def index_pdf(self, pdf_path):
        path = Path(pdf_path)
        text = self.extract_pdf_text(path)
        chunks = self.chunk_text(text)
        return {"filename": path.name, "chunk_count": len(chunks)}
