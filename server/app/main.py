from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.core.database import init_db
from app.routes import (
    auth_routes,
    course_routes,
    interview_routes,
    learning_routes,
    lesson_routes,
    progress_routes,
    resume_routes,
    study_plan_routes,
)
from app.utils.logger import logger

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    logger.info("Database initialized")
    yield


app = FastAPI(
    title=settings.app_name,
    description="AI-powered student placement preparation platform",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routes.router)
app.include_router(resume_routes.router)
app.include_router(interview_routes.router)
app.include_router(study_plan_routes.router)
app.include_router(progress_routes.router)
app.include_router(course_routes.router)
app.include_router(lesson_routes.router)
app.include_router(learning_routes.router)


@app.get("/")
def root():
    return {"message": "Placement Copilot API", "docs": "/docs"}


@app.get("/health", tags=["system"])
def health():
    return {"status": "ok"}
