from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import os

from routers import auth, scraping, courses
from config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Starting up Coursera Platform API...")
    yield
    # Shutdown
    print("Shutting down...")


app = FastAPI(
    title="Coursera Platform API",
    description="API for Coursera content scraping and management",
    version="1.0.0",
    lifespan=lifespan
)

# CORS
# Parse CORS_ORIGINS from comma-separated string
cors_origins = [origin.strip() for origin in settings.CORS_ORIGINS.split(",")]

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(scraping.router, prefix="/scrape", tags=["scraping"])
app.include_router(courses.router, prefix="/courses", tags=["courses"])


@app.get("/")
async def root():
    return {"message": "Coursera Platform API", "version": "1.0.0"}


@app.get("/health")
async def health():
    return {"status": "healthy"}
