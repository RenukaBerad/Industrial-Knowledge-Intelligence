import chromadb
from pathlib import Path


DB_PATH = Path(__file__).resolve().parents[3] / "data" / "chroma_db"

client = chromadb.PersistentClient(path=str(DB_PATH))


collection = client.get_or_create_collection(
    name="industrial_documents"
)

def store_embeddings(chunks, embeddings, document_name):

    ids = [
        f"{document_name}_chunk_{i}"
        for i in range(len(chunks))
    ]

    documents = [
        chunk["text"] for chunk in chunks
    ]

    metadatas = [
        {
            "page": chunk["page"],
            "source": document_name
        }
        for chunk in chunks
    ]

    collection.upsert(
        ids=ids,
        embeddings=embeddings.tolist(),
        documents=documents,
        metadatas=metadatas
    )

    return len(ids)