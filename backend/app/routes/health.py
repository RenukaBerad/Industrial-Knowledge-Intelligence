from fastapi import APIRouter

router = APIRouter()  # creates a router object

# APIRouter basically clubs realted api endpoints

# health_router = APIRouter()
# document_router = APIRouter()
# chat_router = APIRouter()
@router.get("/health")
def health_check():
    return {
        "status" : "healthy",
        "message" : "Industrial Knowledge Intelligence backend is running successfully"
    }