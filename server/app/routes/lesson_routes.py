from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.schemas.exercise_schema import (
    ExerciseListItem,
    ExerciseSubmitRequest,
    ExerciseSubmitResponse,
)
from app.schemas.lesson_schema import (
    LessonDetailResponse,
    LessonProgressResponse,
    LessonProgressUpdateRequest,
)
from app.services.lesson_service import LessonService

router = APIRouter(prefix="/lessons", tags=["Learn Hub - Lessons"])


@router.get("/{lesson_id}", response_model=LessonDetailResponse)
def get_lesson(
    lesson_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    lesson = LessonService.get_by_id(db, current_user.id, lesson_id)
    if not lesson:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lesson not found")
    return lesson


@router.patch("/{lesson_id}/progress", response_model=LessonProgressResponse)
def update_lesson_progress(
    lesson_id: int,
    payload: LessonProgressUpdateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = LessonService.update_progress(db, current_user.id, lesson_id, payload)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lesson not found")
    return result


@router.get("/{lesson_id}/exercises", response_model=list[ExerciseListItem])
def get_lesson_exercises(
    lesson_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return LessonService.get_exercises(db, lesson_id)


@router.post("/{lesson_id}/exercises/{exercise_id}/submit", response_model=ExerciseSubmitResponse)
def submit_exercise(
    lesson_id: int,
    exercise_id: int,
    payload: ExerciseSubmitRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = LessonService.submit_exercise(
        db=db,
        user_id=current_user.id,
        lesson_id=lesson_id,
        exercise_id=exercise_id,
        answer=payload.answer,
    )
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exercise not found")
    return result