from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.schemas.interview_schema import (
    AnswerFeedbackResponse,
    InterviewAnswerRequest,
    InterviewDetailResponse,
    InterviewHistoryItem,
    InterviewStartRequest,
    InterviewStartResponse,
)
from app.services.interview_service import InterviewService

router = APIRouter(prefix="/interview", tags=["Interview"])


@router.post("/start", response_model=InterviewStartResponse)
async def start_interview(
    payload: InterviewStartRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await InterviewService.start_session(db, current_user, payload)


@router.post("/{interview_id}/answer", response_model=AnswerFeedbackResponse)
async def submit_answer(
    interview_id: int,
    payload: InterviewAnswerRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return await InterviewService.submit_answer(
            db, current_user, interview_id, payload.answer
        )
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@router.get("/history", response_model=list[InterviewHistoryItem])
def interview_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return InterviewService.get_history(db, current_user.id)


@router.get("/{interview_id}", response_model=InterviewDetailResponse)
def get_interview(
    interview_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    interview = InterviewService.get_by_id(db, current_user.id, interview_id)
    if not interview:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Interview not found")
    return interview
