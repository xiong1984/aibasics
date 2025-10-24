"""
FastAPI main application.
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
import logging
import time

from src.config.database import create_tables
from src.config.settings import settings

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Create FastAPI application
app = FastAPI(
    title="AI Personal Writing Assistant API",
    description="API for AI-powered personal writing style assistant",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_HOSTS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add trusted host middleware
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=settings.ALLOWED_HOSTS
)


@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    """Add processing time header to responses."""
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response


@app.on_event("startup")
async def startup_event():
    """Initialize database tables and other startup tasks."""
    logger.info("Starting up AI Personal Writing Assistant API...")

    # Create database tables
    create_tables()
    logger.info("Database tables created successfully")

    logger.info("API startup completed successfully")


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup tasks on shutdown."""
    logger.info("Shutting down AI Personal Writing Assistant API...")


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "AI Personal Writing Assistant API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "timestamp": time.time(),
        "version": "1.0.0"
    }


# Include API routers
# from src.api.routes import users, style_profiles, content, platforms, analysis, quality
# app.include_router(users.router, prefix="/api/v1/users", tags=["users"])
# app.include_router(style_profiles.router, prefix="/api/v1/style-profiles", tags=["style-profiles"])
# app.include_router(content.router, prefix="/api/v1/content", tags=["content"])
# app.include_router(platforms.router, prefix="/api/v1/platforms", tags=["platforms"])
# app.include_router(analysis.router, prefix="/api/v1/analysis", tags=["analysis"])
# app.include_router(quality.router, prefix="/api/v1/quality", tags=["quality"])


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )