import json

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.ai.resume_analyzer import analyze_resume
from app.models.resume import Resume
from app.models.user import User
from app.schemas.resume_schema import (
    ResumeAnalysisResponse,
    ResumeDetailResponse,
    ResumeHistoryItem,
    parse_json_list,
    parse_suggestions,
)
from app.utils.file_parser import extract_text_from_pdf
from app.utils.helpers import clamp_score


def looks_like_resume(text: str) -> bool:
    """
    Simple check to avoid rating certificates/screenshots as resumes.
    """
    if not text:
        return False

    t = text.lower()

    resume_keywords = [
        "education",
        "skills",
        "technical skills",
        "projects",
        "experience",
        "internship",
        "objective",
        "summary",
        "achievements",
        "certifications",
    ]

    found = sum(1 for kw in resume_keywords if kw in t)

    certificate_words = [
        "certificate",
        "certifies",
        "successfully completed",
        "issued on",
        "freecodecamp",
        "javascript algorithms and data structures",
    ]

    cert_hits = sum(1 for kw in certificate_words if kw in t)

    # If it looks strongly like a certificate and not like a resume
    if cert_hits >= 2 and found < 3:
        return False

    return found >= 3


class ResumeService:
    @staticmethod
    async def analyze_and_save(
        db: Session,
        user: User,
        file: UploadFile,
    ) -> ResumeAnalysisResponse:
        extracted_text = await extract_text_from_pdf(file)

        # HARD GUARD: if uploaded file is not a real resume, do not send it to AI
        if not looks_like_resume(extracted_text):
            strengths = ["Document uploaded successfully"]
            weaknesses = [
                "This uploaded file does not appear to be a real resume",
                "It looks like a certificate or another non-resume document",
                "Missing proper resume sections like education, skills, projects, and experience",
            ]
            missing_skills = [
                "Education section",
                "Technical skills section",
                "Projects section",
                "Resume summary/objective",
            ]
            suggestions = {
                "ats_issues": [
                    "Uploaded file is not a proper ATS-friendly resume"
                ],
                "project_feedback": [
                    "Create a one-page placement resume before running analysis"
                ],
                "summary": "This file appears to be a certificate or non-resume document, not a proper placement resume.",
            }

            resume = Resume(
                user_id=user.id,
                file_name=file.filename or "resume.pdf",
                extracted_text=extracted_text,
                score=15,
                strengths=json.dumps(strengths),
                weaknesses=json.dumps(weaknesses),
                missing_skills=json.dumps(missing_skills),
                suggestions=json.dumps(suggestions),
            )
            db.add(resume)
            db.commit()
            db.refresh(resume)

            return ResumeAnalysisResponse(
                id=resume.id,
                file_name=resume.file_name,
                score=resume.score,
                strengths=strengths,
                weaknesses=weaknesses,
                missing_skills=missing_skills,
                ats_issues=suggestions["ats_issues"],
                project_feedback=suggestions["project_feedback"],
                summary=suggestions["summary"],
                created_at=resume.created_at,
            )

        # Only if it actually looks like a resume -> use AI
        analysis = await analyze_resume(extracted_text, user.target_company)

        score = clamp_score(analysis.get("score", 0))
        strengths = analysis.get("strengths", [])
        weaknesses = analysis.get("weaknesses", [])
        missing_skills = analysis.get("missing_skills", [])
        suggestions = {
            "ats_issues": analysis.get("ats_issues", []),
            "project_feedback": analysis.get("project_feedback", []),
            "summary": analysis.get("summary", ""),
        }

        resume = Resume(
            user_id=user.id,
            file_name=file.filename or "resume.pdf",
            extracted_text=extracted_text,
            score=score,
            strengths=json.dumps(strengths),
            weaknesses=json.dumps(weaknesses),
            missing_skills=json.dumps(missing_skills),
            suggestions=json.dumps(suggestions),
        )
        db.add(resume)
        db.commit()
        db.refresh(resume)

        return ResumeAnalysisResponse(
            id=resume.id,
            file_name=resume.file_name,
            score=resume.score,
            strengths=strengths,
            weaknesses=weaknesses,
            missing_skills=missing_skills,
            ats_issues=suggestions["ats_issues"],
            project_feedback=suggestions["project_feedback"],
            summary=suggestions["summary"],
            created_at=resume.created_at,
        )

    @staticmethod
    def get_history(db: Session, user_id: int) -> list[ResumeHistoryItem]:
        resumes = (
            db.query(Resume)
            .filter(Resume.user_id == user_id)
            .order_by(Resume.created_at.desc())
            .all()
        )
        return [ResumeHistoryItem.model_validate(r) for r in resumes]

    @staticmethod
    def get_by_id(db: Session, user_id: int, resume_id: int) -> ResumeDetailResponse | None:
        resume = (
            db.query(Resume)
            .filter(Resume.id == resume_id, Resume.user_id == user_id)
            .first()
        )
        if not resume:
            return None

        suggestions = parse_suggestions(resume.suggestions)
        return ResumeDetailResponse(
            id=resume.id,
            file_name=resume.file_name,
            score=resume.score,
            strengths=parse_json_list(resume.strengths),
            weaknesses=parse_json_list(resume.weaknesses),
            missing_skills=parse_json_list(resume.missing_skills),
            suggestions=suggestions,
            summary=suggestions.get("summary", ""),
            created_at=resume.created_at,
        )