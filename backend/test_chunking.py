from app.services.pdf_service import extract_text_from_pdf
from app.services.chunking_service import chunk_text

file_path = "../data/uploads/TY_Syllabus.pdf"

extracted_pages = extract_text_from_pdf(file_path) 

chunks = chunk_text(extracted_pages)

print("Total chunks generated:", len(chunks))

for index, chunk in enumerate(chunks):
  print(f"\nChunk {index + 1}")
  print("Page:", chunk["page"])
  print("Text:", chunk["text"])