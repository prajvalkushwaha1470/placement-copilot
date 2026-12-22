from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field


class CourseListItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    slug: str
    title: str
    description: str
    category: str
    level: str
    estimated_hours: int
    is_published: bool
    created_at: datetime
    lesson_count: int = 0
    completed_lessons: int = 0
    progress_percent: int = 0

    # NEW AI / recommendation fields
    recommended: bool = False
    ai_reason: Optional[str] = None
    priority_score: int = 0
    skills: List[str] = Field(default_factory=list)


class CourseDetailResponse(BaseModel):
    id: int
    slug: str
    title: str
    description: str
    category: str
    level: str
    estimated_hours: int
    is_published: bool
    created_at: datetime
    lesson_count: int
    completed_lessons: int
    progress_percent: int

    # NEW AI / recommendation fields
    recommended: bool = False
    ai_reason: Optional[str] = None
    priority_score: int = 0
    skills: List[str] = Field(default_factory=list)


class RecommendedCoursesResponse(BaseModel):
    user_target_role: Optional[str] = None
    user_target_company: Optional[str] = None
    recommendations: List[CourseListItem]