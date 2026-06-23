import json
from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field


class ResumeAnalysisResponse(BaseModel):
    id: int
    file_name: str
    score: int
    strengths: List[str]
    weaknesses: List[str]
    missing_skills: List[str]
    ats_issues: List[str]
    project_feedback: List[str]
    summary: str
    created_at: datetime


class ResumeHistoryItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    file_name: str
    score: int
    created_at: datetime


class ResumeDetailResponse(BaseModel):
    id: int
    file_name: str
    score: int
    strengths: List[str]
    weaknesses: List[str]
    missing_skills: List[str]
    suggestions: dict
    summary: str
    created_at: datetime


def parse_json_list(value: str | None) -> List[str]:
    if not value:
        return []
    try:
        data = json.loads(value)
        return data if isinstance(data, list) else []
    except json.JSONDecodeError:
        return []


def parse_suggestions(value: str | None) -> dict:
    if not value:
        return {"ats_issues": [], "project_feedback": [], "summary": ""}
    try:
        data = json.loads(value)
        return data if isinstance(data, dict) else {}
    except json.JSONDecodeError:
        return {"ats_issues": [], "project_feedback": [], "summary": ""}
