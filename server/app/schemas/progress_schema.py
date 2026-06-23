from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel

from app.schemas.interview_schema import InterviewHistoryItem
from app.schemas.resume_schema import ResumeHistoryItem
from app.schemas.study_plan_schema import StudyPlanHistoryItem
from app.schemas.user_schema import UserResponse


class DashboardStat(BaseModel):
    label: str
    value: str
    hint: Optional[str] = None


class DashboardResponse(BaseModel):
    profile: UserResponse
    latest_resume_score: Optional[int] = None
    resume_count: int
    interview_sessions_completed: int
    average_interview_score: Optional[float] = None
    latest_study_plan: Optional[StudyPlanHistoryItem] = None
    weak_topics: List[str]
    stats: List[DashboardStat]
    recent_resumes: List[ResumeHistoryItem]
    recent_interviews: List[InterviewHistoryItem]
