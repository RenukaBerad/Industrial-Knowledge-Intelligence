from app.services.embedding_service import generate_query_embedding
from app.services.vector_db_service import search_similar_chunks
from app.services.llm_service import generate_response


def answer_question(question):

    # Step 1: Convert question into an embedding
    query_embedding = generate_query_embedding(question)

    # Step 2: Retrieve relevant document chunks
    retrieved_chunks = search_similar_chunks(query_embedding)

    # Step 3: Check whether relevant information was found
    if not retrieved_chunks:
        return {
            "answer": "I couldn't find sufficient information in the uploaded documents.",
            "sources": []
        }

    # Step 4: Prepare context from retrieved chunks
    context = ""

    for chunk in retrieved_chunks:
        context += f"""
        Document: {chunk['source']}
        Page: {chunk['page']}
        Content: {chunk['text']}
        """

    # Step 5: Create prompt for the LLM
    prompt = f"""
    You are an industrial document assistant.

    Answer the user's question using ONLY the provided context.

    If the context does not contain the answer, say that
    sufficient information is not available.

    Mention the document name and page number supporting your answer.
    Do not invent information or references.

    Context:
    {context}

    Question:
    {question}
    """

    # Step 6: Generate answer using Groq
    answer = generate_response(prompt)

    sources = []

    for chunk in retrieved_chunks:
        source = {
        "document": chunk["source"],
        "page": chunk["page"]
    }
        if source not in sources:
            sources.append(source)

    return {
    "answer": answer,
    "sources": sources
}
