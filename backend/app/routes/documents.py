from app.services.pdf_service import extract_text_from_pdf
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.vector_db_service import delete_document_embeddings
from app.services.indexing_service import index_document
from pathlib import Path
import pymupdf

router = APIRouter()

UPLOAD_DIR = Path(__file__).resolve().parents[3] / "data" / "uploads"


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    file_path = UPLOAD_DIR / Path(file.filename).name

    content = await file.read()

    try:
        with pymupdf.open(stream=content, filetype="pdf") as document:
            if document.page_count == 0:
               raise ValueError("PDF contains no pages")

    except Exception:
        raise HTTPException(
           status_code=400,
           detail="Invalid or corrupted PDF file"
    )

    with open(file_path, "wb") as f:
        f.write(content)

    try:
        result = index_document(file_path, file.filename)

    except Exception as e:
        file_path.unlink(missing_ok=True)

        delete_document_embeddings(file.filename)

        raise HTTPException(
          status_code=500,
          detail="Document processing failed. Please upload a valid PDF."
    ) from e

    return  {
    "message": result["message"],
    "filename": result["document_name"],
    "total_chunks": result["total_chunks"]
}

@router.get("/documents")
def list_documents():

    if not UPLOAD_DIR.exists():
        return {"documents": []}

    documents = []

    for file in UPLOAD_DIR.iterdir():

        if file.is_file() and file.suffix.lower() == ".pdf":
            documents.append({
                "filename": file.name,
                "size_bytes": file.stat().st_size
            })

    return {
        "total_documents": len(documents),
        "documents": documents
    }

@router.delete("/documents/{document_name}")
def delete_document(document_name: str):

    file_path = UPLOAD_DIR / document_name

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    delete_document_embeddings(document_name)

    file_path.unlink()

    return {
        "message": "Document and its embeddings deleted successfully!",
        "filename": document_name
    }