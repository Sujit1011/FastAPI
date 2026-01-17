from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import models and database
from database import engine, Base
from models import Item
from routes import items, health

# Create tables
Base.metadata.create_all(bind=engine)

# Lifespan context manager
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Application started")
    yield
    # Shutdown
    print("Application shutdown")

# Create FastAPI app
app = FastAPI(
    title="FastAPI + React App",
    description="Full-stack application with FastAPI backend and React frontend",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS middleware
origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:5173",
    "127.0.0.1:3000",
    "127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router)
app.include_router(items.router, prefix="/api/items", tags=["items"])

@app.get("/")
def read_root():
    return {"message": "Welcome to FastAPI + React App", "version": "1.0.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
