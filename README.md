# EduPlan AI

EduPlan AI is a Flask-based educational workflow platform for generating structured, curriculum-aware lesson plans, assessments, worksheets, presentations, and export-ready classroom resources.

The app is intentionally not a chatbot. It uses structured forms, a deterministic rule engine, retrieval hooks, validation, version history, and evidence-backed sections.

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python seed.py
python run.py
```

Then open `http://127.0.0.1:5000`.

## Optional AI Setup

Set `GEMINI_API_KEY` in a `.env` file to enable Gemini-backed generation. Without a key, the app uses a deterministic structured generator so the workflow remains fully usable for development and demos.

```env
SECRET_KEY=change-me
GEMINI_API_KEY=your-key
DATABASE_URL=sqlite:///eduplan.db
```

## Architecture

- `routes/`: Flask blueprints only.
- `services/`: orchestration and business workflows.
- `models/`: SQLAlchemy models.
- `prompts/`: LLM prompt templates.
- `rag/`: document ingestion and retrieval.
- `rule_engine/`: deterministic educational rules.
- `validators/`: validation checks.
- `exports/`: PDF, DOCX, PPTX, JSON exporters.
- `templates/` and `static/`: UI.

## Current Scope

This implementation includes the complete workflow shell, structured lesson generation, rule-based recommendations, evidence panel, compliance scoring, modular section regeneration, version history, template saving, document upload/index metadata, dashboard analytics, and exports.

Full production RAG requires installing the dependencies and uploading source PDFs. Gemini generation is enabled when the API key is present.
