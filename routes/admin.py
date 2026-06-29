from pathlib import Path

from flask import Blueprint, current_app, redirect, render_template, request, url_for
from werkzeug.utils import secure_filename

from models import KnowledgeDocument, db
from rag import RetrievalService

admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/knowledge", methods=["GET", "POST"])
def knowledge():
    if request.method == "POST":
        uploaded = request.files.get("document")
        if uploaded and uploaded.filename:
            filename = secure_filename(uploaded.filename)
            destination = Path(current_app.config["UPLOAD_FOLDER"]) / filename
            uploaded.save(destination)
            index_result = {"chunk_count": 0}
            indexed = False
            try:
                index_result = RetrievalService(current_app.config["CHROMA_DIR"]).index_pdf(destination)
                indexed = True
            except Exception:
                indexed = False
            document = KnowledgeDocument(
                title=request.form.get("title") or filename,
                filename=filename,
                category=request.form.get("category", "Curriculum"),
                board=request.form.get("board") or None,
                subject=request.form.get("subject") or None,
                indexed=indexed,
                chunk_count=index_result.get("chunk_count", 0),
            )
            db.session.add(document)
            db.session.commit()
        return redirect(url_for("admin.knowledge"))

    documents = KnowledgeDocument.query.order_by(KnowledgeDocument.created_at.desc()).all()
    return render_template("admin/knowledge.html", documents=documents)
