from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.core.config import settings
from app.database import Base, engine
from app.auth.routes import router as auth_router
from app.users.routes import router as users_router
from app.bookings.routes import router as bookings_router
from app.favorites.routes import router as favorites_router
from app.searches.routes import router as searches_router
from app.attractions.routes import router as attractions_router


def create_app() -> FastAPI:
    app = FastAPI(title=settings.app_name, debug=settings.debug)

    # CORS (allow all for now; customize as needed)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Mount media for profile images
    app.mount("/media", StaticFiles(directory=settings.media_root), name="media")

    # Include routers
    app.include_router(auth_router)
    app.include_router(users_router)
    app.include_router(bookings_router)
    app.include_router(favorites_router)
    app.include_router(searches_router)
    app.include_router(attractions_router)

    return app


app = create_app()

# Ensure metadata/tables exist for quick start when not using Alembic yet
Base.metadata.create_all(bind=engine)
