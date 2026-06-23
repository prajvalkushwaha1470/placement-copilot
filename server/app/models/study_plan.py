from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.core.database import Base


class StudyPlan(Base):
    __tablename__ = "study_plans"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    target_company = Column(String(255), nullable=False)
    target_role = Column(String(255), nullable=False)
    weak_topics = Column(Text, nullable=True)
    hours_per_day = Column(Integer, nullable=False)
    duration_weeks = Column(Integer, nullable=False)
    skill_level = Column(String(50), nullable=False)
    generated_plan_json = Column(Text, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    user = relationship("User", back_populates="study_plans")
