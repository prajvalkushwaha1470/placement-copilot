import json
from datetime import datetime
from typing import List, Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


SkillLevel = Literal["beginner", "intermediate", "advanced"]


class StudyPlanGenerateRequest(BaseModel):
    target_company: str = Field(min_length=2, max_length=255)
    target_role: str = Field(min_length=2, max_length=255)
    weak_topics: List[str] = Field(default_factory=list)
    hours_per_day: int = Field(ge=1, le=12)
    duration_weeks: int = Field(ge=1, le=24)
    skill_level: SkillLevel = "intermediate"


class StudyWeekPlan(BaseModel):
    week: int
    focus: str
    tasks: List[str]
    coding_goals: List[str] = Field(default_factory=list)
    aptitude_goals: List[str] = Field(default_factory=list)
    interview_goals: List[str] = Field(default_factory=list)


class StudyPlanResponse(BaseModel):
    id: int
    target_company: str
    target_role: str
    weak_topics: List[str]
    hours_per_day: int
    duration_weeks: int
    skill_level: str
    weeks: List[StudyWeekPlan]
    summary: str
    created_at: datetime


class StudyPlanHistoryItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    target_company: str
    target_role: str
    duration_weeks: int
    skill_level: str
    created_at: datetime
