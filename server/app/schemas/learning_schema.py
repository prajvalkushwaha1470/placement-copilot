from datetime import datetime
from typing import List, Literal, Optional

from pydantic import BaseModel, Field

TutorLanguage = Literal["english", "hindi", "hinglish"]
TutorMode = Literal["beginner", "detailed", "interview", "revision"]
MessageRole = Literal["user", "assistant"]


class LearningSessionCreateRequest(BaseModel):
    course_id: int
    lesson_id: int
    language: TutorLanguage = "english"
    mode: TutorMode = "beginner"


class LearningMessageCreateRequest(BaseModel):
    content: str = Field(min_length=1, max_length=4000)


class LearningMessageResponse(BaseModel):
    id: int
    role: MessageRole
    content: str
    created_at: datetime


class LearningRecommendationItem(BaseModel):
    title: str
    description: str
    action: str


class LearningSessionResponse(BaseModel):
    id: int
    course_id: int
    lesson_id: int
    language: TutorLanguage
    mode: TutorMode
    created_at: datetime
    messages: List[LearningMessageResponse] = Field(default_factory=list)

    # NEW
    course_title: str = ""
    lesson_title: str = ""
    starter_prompts: List[str] = Field(default_factory=list)
    recommendations: List[LearningRecommendationItem] = Field(default_factory=list)