from app.services.pdf_service import extract_text_from_pdf

file_path = "../data/uploads/TY_Syllabus.pdf"

pages = extract_text_from_pdf(file_path)

for page in pages:
    print(f"\nPage Number: {page['page']}")
    print(page["text"])