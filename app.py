"""FastAPI application entry point for Adler AI."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.core.config import settings
from backend.core.database import SessionLocal, init_db
from backend.routes import (
    adler_router,
    auth_router,
    clinical_intelligence_router,
    whatsapp_router,
)
from backend.services.app_bootstrap import ensure_shared_account

app = FastAPI(title=settings.app_name, version="0.1.0")

allow_all_origins = "*" in settings.adler_cors_origins

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if allow_all_origins else list(settings.adler_cors_origins),
    allow_credentials=not allow_all_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
    init_db()
    db = SessionLocal()
    try:
        ensure_shared_account(db)
    finally:
        db.close()


@app.get("/", summary="Service health check")
def root() -> dict[str, str]:
    return {
        "service": settings.app_name,
        "status": "ok",
        "docs": "/docs",
        "adler_health": "/api/adler/health",
    }


app.include_router(auth_router)
app.include_router(adler_router)
app.include_router(clinical_intelligence_router)
app.include_router(whatsapp_router)
