from app.services.vector_db_service import collection

print("ChromaDB connected successfully!")
print("Collection name:", collection.name)
print("Total records:", collection.count())