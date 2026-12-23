from app.services.rag_service import answer_question

question = "What are the prerequisites for Theory of Computation?"

result = answer_question(question)

print("\nAnswer:")
print(result["answer"])

print("\nSources:")
for source in result["sources"]:
    print(f"Document: {source['source']}")
    print(f"Page: {source['page']}")
    print(f"Retrieved Text: {source['text']}")
    print("-" * 40)
    