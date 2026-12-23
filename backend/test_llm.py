from app.services.llm_service import generate_response

prompt = "Explain what RAG is in simple language."

answer = generate_response(prompt)

print("Groq Response:")
print(answer)