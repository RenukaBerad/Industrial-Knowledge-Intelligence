from app.routes.health import router as health_router
from app.routes.documents import router as documents_router
from fastapi import FastAPI

app = FastAPI(
    title="Industrial Knowledge Intelligence",
    description="An AI-powered industrial document intelligence system",
    version="1.0.0"
)
#app is our main FastAPI application object.
app.include_router(health_router)
app.include_router(documents_router)
@app.get("/")
def home():
    return {
        "message": "Welcome to Industrial Knowledge Intelligence!",
        "status": "Backend is running successfully"
    }