from app.routes.health import router as health_router
from app.routes.documents import router as documents_router
from fastapi import FastAPI
from app.routes.chat import router as chat_router
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(
    title="Industrial Knowledge Intelligence",
    description="An AI-powered industrial document intelligence system",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
#app is our main FastAPI application object.
app.include_router(health_router)
app.include_router(documents_router)
app.include_router(chat_router)
@app.get("/")
def home():
    return {
        "message": "Welcome to Industrial Knowledge Intelligence!",
        "status": "Backend is running successfully"
    }