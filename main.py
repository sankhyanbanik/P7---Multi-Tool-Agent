from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router as api_router
from app.core.logging import logger


# =========================
# APP INITIALIZATION
# =========================
def create_app() -> FastAPI:
    """
    Application factory (production best practice)
    """
    logger.info("Creating FastAPI application...")

    app = FastAPI(
        title="Multi-Tool Agent API",
        description="Production-grade Agentic AI system with tool usage",
        version="1.0.0",
    )

    # =========================
    # MIDDLEWARE (CORS)
    # =========================
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # change in production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # =========================
    # ROUTES
    # =========================
    app.include_router(api_router)

    return app


# Create app instance
app = create_app()


# =========================
# ROOT ENDPOINT
# =========================
@app.get("/")
def root():
    return {
        "message": "Multi-Tool Agent API is running",
        "docs": "/docs",
    }