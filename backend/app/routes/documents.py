from app.services.pdf_service import extract_text_from_pdf
from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path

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

    with open(file_path, "wb") as f:
        f.write(content)

    extracted_pages = extract_text_from_pdf(file_path)
    return {
    "message": "PDF uploaded and text extracted successfully",
    "filename": file.filename,
    "total_pages": len(extracted_pages),
    "extracted_text": extracted_pages
}