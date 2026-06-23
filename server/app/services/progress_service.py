import json

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.interview import Interview
from app.models.resume import Resume
from app.models.study_plan import StudyPlan
from app.models.user import User
from app.schemas.interview_schema import InterviewHistoryItem
from app.schemas.progress_schema import DashboardResponse, DashboardStat
from app.schemas.resume_schema import ResumeHistoryItem
from app.schemas.study_plan_schema import StudyPlanHistoryItem
from app.schemas.user_schema import UserResponse


class ProgressService:
    @staticmethod
    def get_dashboard(db: Session, user: User) -> DashboardResponse:
        resumes = (
            db.query(Resume)
            .filter(Resume.user_id == user.id)
            .order_by(Resume.created_at.desc())
            .limit(5)
            .all()
        )
        interviews = (
            db.query(Interview)
            .filter(Interview.user_id == user.id)
            .order_by(Interview.created_at.desc())
            .limit(5)
            .all()
        )
        latest_plan = (
            db.query(StudyPlan)
            .filter(StudyPlan.user_id == user.id)
            .order_by(StudyPlan.created_at.desc())
            .first()
        )

        resume_count = db.query(Resume).filter(Resume.user_id == user.id).count()
        completed_interviews = (
            db.query(Interview)
            .filter(Interview.user_id == user.id, Interview.score.isnot(None))
            .count()
        )
        avg_score = (
            db.query(func.avg(Interview.score))
            .filter(Interview.user_id == user.id, Interview.score.isnot(None))
            .scalar()
        )

        latest_resume_score = resumes[0].score if resumes else None
        weak_topics: list[str] = []
        if latest_plan and latest_plan.weak_topics:
            try:
                weak_topics = json.loads(latest_plan.weak_topics)
            except json.JSONDecodeError:
                weak_topics = []

        stats = [
            DashboardStat(
                label="Resume Reviews",
                value=str(resume_count),
                hint="Total analyses completed",
            ),
            DashboardStat(
                label="Mock Interviews",
                value=str(completed_interviews),
                hint="Completed sessions",
            ),
            DashboardStat(
                label="Latest Resume Score",
                value=str(latest_resume_score) if latest_resume_score is not None else "—",
                hint="Out of 100",
            ),
            DashboardStat(
                label="Avg Interview Score",
                value=f"{avg_score:.0f}" if avg_score else "—",
                hint="Across completed sessions",
            ),
        ]

        return DashboardResponse(
            profile=UserResponse.model_validate(user),
            latest_resume_score=latest_resume_score,
            resume_count=resume_count,
            interview_sessions_completed=completed_interviews,
            average_interview_score=float(avg_score) if avg_score else None,
            latest_study_plan=(
                StudyPlanHistoryItem.model_validate(latest_plan) if latest_plan else None
            ),
            weak_topics=weak_topics,
            stats=stats,
            recent_resumes=[ResumeHistoryItem.model_validate(r) for r in resumes],
            recent_interviews=[InterviewHistoryItem.model_validate(i) for i in interviews],
        )
