from app.services.pdf_service import extract_text_from_pdf
from app.services.chunking_service import chunk_text
from app.services.embedding_service import generate_embeddings

file_path = "../data/uploads/TY_Syllabus.pdf"

# Step 1: Extract text
extracted_pages = extract_text_from_pdf(file_path)

# Step 2: Generate chunks
chunks = chunk_text(extracted_pages)

# Step 3: Generate embeddings
embeddings = generate_embeddings(chunks)

print("Total chunks:", len(chunks))
print("Total embeddings:", len(embeddings))
print("Dimensions of each embedding:", len(embeddings[0]))