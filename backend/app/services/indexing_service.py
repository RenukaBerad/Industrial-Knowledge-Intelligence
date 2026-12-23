from app.services.pdf_service import extract_text_from_pdf
from app.services.chunking_service import chunk_text
from app.services.embedding_service import generate_embeddings
from app.services.vector_db_service import store_embeddings
def index_document(file_path, document_name):
    # Step 1: Extract text
    extracted_pages = extract_text_from_pdf(file_path)

    # Step 2: Generate chunks
    chunks = chunk_text(extracted_pages)

    # Step 3: Generate embeddings
    embeddings = generate_embeddings(chunks)

    # Step 4: Store embeddings
    stored_count = store_embeddings(chunks, embeddings, document_name)

    return {
    "document_name": document_name,
    "total_chunks": stored_count,
    "message": "Document indexed successfully!"
}
