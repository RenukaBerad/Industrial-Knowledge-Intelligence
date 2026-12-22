from pathlib import Path

from app.services.pdf_service import extract_text_from_pdf
from app.services.chunking_service import chunk_text
from app.services.embedding_service import generate_embeddings
from app.services.vector_db_service import store_embeddings, collection


file_path = "../data/uploads/TY_Syllabus.pdf"

# Step 1: Extract text
extracted_pages = extract_text_from_pdf(file_path)

# Step 2: Generate chunks
chunks = chunk_text(extracted_pages)

# Step 3: Generate embeddings
embeddings = generate_embeddings(chunks)

# Step 4: Store everything in ChromaDB
document_name = Path(file_path).name

stored_count = store_embeddings(
    chunks,
    embeddings,
    document_name
)

print("Successfully stored embeddings!")
print("Records stored:", stored_count)
print("Total records in ChromaDB:", collection.count())