from app.services.indexing_service import index_document
from app.services.vector_db_service import collection
file_path = "../data/uploads/TY_Syllabus.pdf"

document_name = "TY_Syllabus.pdf"
collection.delete(
    where={"source": document_name}
)
result = index_document(file_path, document_name)

print(result)

