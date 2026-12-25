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

def search_similar_chunks(query_embedding, top_k=3):

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=top_k
    )

    retrieved_chunks = []
    DISTANCE_THRESHOLD = 1.2
    for i in range(len(results["documents"][0])):
        distance = results["distances"][0][i]
        if distance > DISTANCE_THRESHOLD:
            continue
        retrieved_chunks.append({
              "text": results["documents"][0][i],
              "page": results["metadatas"][0][i]["page"],
              "source": results["metadatas"][0][i]["source"],
              "distance": distance
})
        

    return retrieved_chunks

def delete_document_embeddings(document_name):

    collection.delete(
        where={"source": document_name}
    )