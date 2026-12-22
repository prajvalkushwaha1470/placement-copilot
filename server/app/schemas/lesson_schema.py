from datetime import datetime
from typing import Any, List, Literal, Optional

from pydantic import BaseModel, Field

ProgressStatus = Literal["not_started", "in_progress", "completed"]


class LessonListItem(BaseModel):
    id: int
    slug: str
    title: str
    summary: str
    order_index: int
    estimated_minutes: int
    status: ProgressStatus = "not_started"
    score: Optional[int] = None


class LessonDetailResponse(BaseModel):
    id: int
    course_id: int
    course_slug: str
    course_title: str
    slug: str
    title: str
    summary: str
    order_index: int
    content: dict[str, Any]
    starter_code: Optional[str] = None
    estimated_minutes: int
    status: ProgressStatus = "not_started"
    score: Optional[int] = None
    created_at: datetime


class LessonProgressUpdateRequest(BaseModel):
    status: ProgressStatus
    score: Optional[int] = Field(default=None, ge=0, le=100)


class LessonProgressResponse(BaseModel):
    lesson_id: int
    status: ProgressStatus
    score: Optional[int] = None
    last_opened_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None


class CourseLessonsResponse(BaseModel):
    course_id: int
    course_slug: str
    course_title: str
    lessons: List[LessonListItem]
    completed_lessons: int
    total_lessons: int
    progress_percent: int
