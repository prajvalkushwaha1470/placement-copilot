from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.schemas.learning_schema import (
    LearningMessageCreateRequest,
    LearningSessionCreateRequest,
    LearningSessionResponse,
)
from app.services.learning_service import LearningService

router = APIRouter(prefix="/learning", tags=["Learn Hub - AI Tutor"])


@router.post("/session", response_model=LearningSessionResponse)
def create_learning_session(
    payload: LearningSessionCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    session = LearningService.create_session(db, current_user, payload)
    if not session:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course or lesson not found")
    return session


@router.post("/session/{session_id}/message", response_model=LearningSessionResponse)
async def send_learning_message(
    session_id: int,
    payload: LearningMessageCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    session = await LearningService.send_message(db, current_user, session_id, payload)
    if not session:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Session not found")
    return session


@router.get("/session/{session_id}", response_model=LearningSessionResponse)
def get_learning_session(
    session_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    session = LearningService.get_session(db, current_user.id, session_id)
    if not session:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Session not found")
    return session
