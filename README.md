Industrial Knowledge Intelligence

An AI-powered document intelligence system designed to help industrial employees retrieve information from technical documents using natural language questions.

Problem Statement

Industrial organisations maintain large collections of technical documents, including equipment manuals, Standard Operating Procedures (SOPs), maintenance reports, and safety guidelines.

Finding specific information in these lengthy documents manually can be time-consuming.

Industrial Knowledge Intelligence aims to simplify this process by allowing employees to upload PDF documents and ask questions in natural language. The system retrieves relevant information and generates answers with references to the original document and page numbers.

Planned Features

Upload industrial PDF documents.

Extract and process document text.

Retrieve relevant information using semantic search.

Generate context-based answers using Retrieval-Augmented Generation (RAG).

Display document names and page references with answers.

View and delete uploaded documents.

Technology Stack

Frontend: React.js

Backend: Python, FastAPI

PDF Processing: PyMuPDF

Embeddings: Sentence Transformers

Vector Database: ChromaDB

LLM: Google Gemini API

RAG Framework: LangChain

Project Status

Currently under development.

Project Structure

Industrial-Knowledge-Intelligence/
├── backend/
├── frontend/
├── data/
│ ├── sample_documents/
│ └── chroma_db/
├── docs/
└── README.md
