from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.schemas.study_plan_schema import (
    StudyPlanGenerateRequest,
    StudyPlanHistoryItem,
    StudyPlanResponse,
)
from app.services.study_plan_service import StudyPlanService

router = APIRouter(prefix="/study-plan", tags=["Study Plan"])


@router.post("/generate", response_model=StudyPlanResponse)
async def generate_study_plan(
    payload: StudyPlanGenerateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await StudyPlanService.generate_and_save(db, current_user, payload)


@router.get("/history", response_model=list[StudyPlanHistoryItem])
def study_plan_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return StudyPlanService.get_history(db, current_user.id)


@router.get("/{plan_id}", response_model=StudyPlanResponse)
def get_study_plan(
    plan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    plan = StudyPlanService.get_by_id(db, current_user.id, plan_id)
    if not plan:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Study plan not found")
    return plan
