"""
Data Analyst Webapp - FastAPI Application Entry Point

This module initializes the FastAPI application, configures middleware,
and includes all API routers. Business logic resides in module/.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

from storage.session_manager import session_manager


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan - initialize and cleanup resources."""
    # Startup: Create uploads directory
    os.makedirs("uploads", exist_ok=True)

    yield

    # Shutdown: Cleanup sessions and temp files
    cleaned = await session_manager.cleanup_expired_sessions()
    print(f"Cleaned up {cleaned} expired sessions")


# Create FastAPI application
app = FastAPI(
    title="Data Analyst Webapp",
    description="Web-based data analysis and visualization platform",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS configuration
frontend_url = os.getenv("FRONTEND_URL", "http://localhost:5173")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[frontend_url, "http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Import and include routers (will be implemented in subsequent phases)
try:
    from api.upload import router as upload_router
    app.include_router(
        upload_router,
        prefix="/api/upload",
        tags=["upload"],
    )
except ImportError:
    pass

try:
    from api.transform import router as transform_router
    app.include_router(
        transform_router,
        prefix="/api/transform",
        tags=["transform"],
    )
except ImportError:
    pass

try:
    from api.analyze import router as analyze_router
    app.include_router(
        analyze_router,
        prefix="/api/analyze",
        tags=["analyze"],
    )
except ImportError:
    pass

try:
    from api.export import router as export_router
    app.include_router(
        export_router,
        prefix="/api/export",
        tags=["export"],
    )
except ImportError:
    pass


# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint for monitoring."""
    return {
        "status": "healthy",
        "active_sessions": session_manager.get_active_session_count()
    }


# Session info endpoint
@app.get("/api/session/{session_id}/info")
async def get_session_info(session_id: str):
    """Get metadata about current session's data."""
    try:
        return session_manager.get_session_metadata(session_id)
    except ValueError as e:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail=str(e))
