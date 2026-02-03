from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.core.config import settings
from app.api.v1 import api_router
from app.database import create_tables
import os

# Create FastAPI application
app = FastAPI(
    title=settings.PROJECT_NAME,
    debug=settings.DEBUG,
    openapi_url=f"{settings.API_V1_PREFIX}/openapi.json"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # В продакшене указать конкретные origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files and templates
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
app.mount("/static", StaticFiles(directory=os.path.join(base_dir, "static")), name="static")
templates = Jinja2Templates(directory=os.path.join(base_dir, "templates"))

# Include API router
app.include_router(api_router, prefix=settings.API_V1_PREFIX)

# Include web views router (without prefix)
from app.api.v1 import web_router
app.include_router(web_router)


@app.on_event("startup")
async def startup_event():
    """Run on application startup"""
    # Create tables if they don't exist
    create_tables()
    print(f"[OK] {settings.PROJECT_NAME} started")
    print(f"[INFO] API docs: http://localhost:8001{settings.API_V1_PREFIX}/docs")
    print(f"[INFO] Web UI: http://localhost:8001/cards")
    print(f"[INFO] API docs: http://localhost:8000{settings.API_V1_PREFIX}/docs")


@app.on_event("shutdown")
async def shutdown_event():
    """Run on application shutdown"""
    print(f"[INFO] {settings.PROJECT_NAME} shutting down")


@app.get("/")
async def root():
    """Redirect to cards page"""
    from fastapi.responses import RedirectResponse
    return RedirectResponse(url="/cards")


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}
