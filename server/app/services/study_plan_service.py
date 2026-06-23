import json

from sqlalchemy.orm import Session

from app.ai.study_plan_generator import generate_study_plan
from app.models.study_plan import StudyPlan
from app.models.user import User
from app.schemas.study_plan_schema import (
    StudyPlanGenerateRequest,
    StudyPlanHistoryItem,
    StudyPlanResponse,
    StudyWeekPlan,
)


class StudyPlanService:
    @staticmethod
    async def generate_and_save(
        db: Session,
        user: User,
        payload: StudyPlanGenerateRequest,
    ) -> StudyPlanResponse:
        plan_data = await generate_study_plan(
            target_company=payload.target_company,
            target_role=payload.target_role,
            weak_topics=payload.weak_topics,
            hours_per_day=payload.hours_per_day,
            duration_weeks=payload.duration_weeks,
            skill_level=payload.skill_level,
        )

        study_plan = StudyPlan(
            user_id=user.id,
            target_company=payload.target_company,
            target_role=payload.target_role,
            weak_topics=json.dumps(payload.weak_topics),
            hours_per_day=payload.hours_per_day,
            duration_weeks=payload.duration_weeks,
            skill_level=payload.skill_level,
            generated_plan_json=json.dumps(plan_data),
        )
        db.add(study_plan)
        db.commit()
        db.refresh(study_plan)

        return StudyPlanService._to_response(study_plan, payload.weak_topics, plan_data)

    @staticmethod
    def get_history(db: Session, user_id: int) -> list[StudyPlanHistoryItem]:
        plans = (
            db.query(StudyPlan)
            .filter(StudyPlan.user_id == user_id)
            .order_by(StudyPlan.created_at.desc())
            .all()
        )
        return [StudyPlanHistoryItem.model_validate(p) for p in plans]

    @staticmethod
    def get_by_id(db: Session, user_id: int, plan_id: int) -> StudyPlanResponse | None:
        plan = (
            db.query(StudyPlan)
            .filter(StudyPlan.id == plan_id, StudyPlan.user_id == user_id)
            .first()
        )
        if not plan:
            return None

        weak_topics = json.loads(plan.weak_topics or "[]")
        plan_data = json.loads(plan.generated_plan_json or "{}")
        return StudyPlanService._to_response(plan, weak_topics, plan_data)

    @staticmethod
    def _to_response(plan: StudyPlan, weak_topics: list, plan_data: dict) -> StudyPlanResponse:
        weeks_raw = plan_data.get("weeks", [])
        weeks = [
            StudyWeekPlan(
                week=w.get("week", idx + 1),
                focus=w.get("focus", ""),
                tasks=w.get("tasks", []),
                coding_goals=w.get("coding_goals", []),
                aptitude_goals=w.get("aptitude_goals", []),
                interview_goals=w.get("interview_goals", []),
            )
            for idx, w in enumerate(weeks_raw)
        ]
        return StudyPlanResponse(
            id=plan.id,
            target_company=plan.target_company,
            target_role=plan.target_role,
            weak_topics=weak_topics,
            hours_per_day=plan.hours_per_day,
            duration_weeks=plan.duration_weeks,
            skill_level=plan.skill_level,
            weeks=weeks,
            summary=plan_data.get("summary", ""),
            created_at=plan.created_at,
        )
