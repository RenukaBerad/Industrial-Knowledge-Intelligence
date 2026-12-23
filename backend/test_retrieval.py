from app.services.embedding_service import generate_query_embedding
from app.services.vector_db_service import search_similar_chunks

question = "What are the objectives of Research Seminar?"

query_embedding = generate_query_embedding(question)

results = search_similar_chunks(query_embedding)

print(results)