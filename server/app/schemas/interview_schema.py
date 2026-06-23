import json
from datetime import datetime
from typing import List, Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


InterviewType = Literal["HR", "Technical", "Mixed"]
Difficulty = Literal["Easy", "Medium", "Hard"]


class InterviewStartRequest(BaseModel):
    interview_type: InterviewType
    target_role: str = Field(min_length=2, max_length=255)
    target_company: Optional[str] = None
    difficulty: Difficulty = "Medium"
    total_questions: int = Field(default=5, ge=3, le=10)


class InterviewStartResponse(BaseModel):
    id: int
    interview_type: str
    target_role: str
    target_company: Optional[str]
    difficulty: str
    total_questions: int
    current_question_index: int
    question: str
    created_at: datetime


class InterviewAnswerRequest(BaseModel):
    answer: str = Field(min_length=1, max_length=5000)


class AnswerFeedbackResponse(BaseModel):
    question: str
    answer: str
    feedback: str
    score: int
    clarity: int
    correctness: int
    confidence: int
    technical_depth: int
    communication: int
    is_complete: bool
    next_question: Optional[str] = None
    overall_feedback: Optional[str] = None
    overall_score: Optional[int] = None


class InterviewAnswerItem(BaseModel):
    question: str
    answer: Optional[str]
    feedback: Optional[str]
    score: Optional[int]


class InterviewDetailResponse(BaseModel):
    id: int
    interview_type: str
    target_role: str
    target_company: Optional[str]
    difficulty: str
    total_questions: int
    score: Optional[int]
    overall_feedback: Optional[str]
    answers: List[InterviewAnswerItem]
    created_at: datetime


class InterviewHistoryItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    interview_type: str
    target_role: str
    difficulty: str
    score: Optional[int]
    total_questions: int
    created_at: datetime
