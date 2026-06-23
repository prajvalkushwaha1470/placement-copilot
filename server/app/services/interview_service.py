import json

from sqlalchemy.orm import Session

from app.ai.interview_feedback import evaluate_answer, generate_overall_feedback
from app.ai.interview_generator import generate_interview_questions
from app.models.interview import Interview, InterviewAnswer
from app.models.user import User
from app.schemas.interview_schema import (
    AnswerFeedbackResponse,
    InterviewDetailResponse,
    InterviewHistoryItem,
    InterviewStartRequest,
    InterviewStartResponse,
    InterviewAnswerItem,
)
from app.utils.helpers import clamp_score


class InterviewService:
    @staticmethod
    async def start_session(
        db: Session,
        user: User,
        payload: InterviewStartRequest,
    ) -> InterviewStartResponse:
        questions = await generate_interview_questions(
            interview_type=payload.interview_type,
            difficulty=payload.difficulty,
            target_role=payload.target_role,
            target_company=payload.target_company,
            count=payload.total_questions,
        )

        interview = Interview(
            user_id=user.id,
            interview_type=payload.interview_type,
            target_role=payload.target_role,
            target_company=payload.target_company,
            difficulty=payload.difficulty,
            total_questions=len(questions),
        )
        db.add(interview)
        db.flush()

        for question in questions:
            db.add(InterviewAnswer(interview_id=interview.id, question=question))

        db.commit()
        db.refresh(interview)

        first_answer = interview.answers[0]
        return InterviewStartResponse(
            id=interview.id,
            interview_type=interview.interview_type,
            target_role=interview.target_role,
            target_company=interview.target_company,
            difficulty=interview.difficulty,
            total_questions=interview.total_questions,
            current_question_index=0,
            question=first_answer.question,
            created_at=interview.created_at,
        )

    @staticmethod
    async def submit_answer(
        db: Session,
        user: User,
        interview_id: int,
        answer_text: str,
    ) -> AnswerFeedbackResponse:
        interview = (
            db.query(Interview)
            .filter(Interview.id == interview_id, Interview.user_id == user.id)
            .first()
        )
        if not interview:
            raise ValueError("Interview not found")

        answers = (
            db.query(InterviewAnswer)
            .filter(InterviewAnswer.interview_id == interview_id)
            .order_by(InterviewAnswer.id.asc())
            .all()
        )

        current = next((a for a in answers if not a.answer), None)
        if not current:
            raise ValueError("All questions already answered")

        evaluation = await evaluate_answer(
            question=current.question,
            answer=answer_text,
            interview_type=interview.interview_type,
            difficulty=interview.difficulty,
            target_role=interview.target_role,
        )

        current.answer = answer_text
        current.feedback = evaluation.get("feedback", "")
        current.score = clamp_score(evaluation.get("score", 0))
        db.commit()

        answered_count = sum(1 for a in answers if a.answer)
        is_complete = answered_count >= len(answers)

        next_question = None
        overall_feedback = None
        overall_score = None

        if is_complete:
            qa_pairs = [{"question": a.question, "answer": a.answer or ""} for a in answers]
            overall = await generate_overall_feedback(
                qa_pairs=qa_pairs,
                interview_type=interview.interview_type,
                target_role=interview.target_role,
            )
            interview.overall_feedback = overall.get("overall_feedback", "")
            interview.score = clamp_score(overall.get("score", 0))
            db.commit()
            overall_feedback = interview.overall_feedback
            overall_score = interview.score
        else:
            next_unanswered = next((a for a in answers if not a.answer), None)
            next_question = next_unanswered.question if next_unanswered else None

        return AnswerFeedbackResponse(
            question=current.question,
            answer=current.answer,
            feedback=current.feedback or "",
            score=current.score or 0,
            clarity=int(evaluation.get("clarity", 3)),
            correctness=int(evaluation.get("correctness", 3)),
            confidence=int(evaluation.get("confidence", 3)),
            technical_depth=int(evaluation.get("technical_depth", 3)),
            communication=int(evaluation.get("communication", 3)),
            is_complete=is_complete,
            next_question=next_question,
            overall_feedback=overall_feedback,
            overall_score=overall_score,
        )

    @staticmethod
    def get_by_id(db: Session, user_id: int, interview_id: int) -> InterviewDetailResponse | None:
        interview = (
            db.query(Interview)
            .filter(Interview.id == interview_id, Interview.user_id == user_id)
            .first()
        )
        if not interview:
            return None

        answers = (
            db.query(InterviewAnswer)
            .filter(InterviewAnswer.interview_id == interview_id)
            .order_by(InterviewAnswer.id.asc())
            .all()
        )

        return InterviewDetailResponse(
            id=interview.id,
            interview_type=interview.interview_type,
            target_role=interview.target_role,
            target_company=interview.target_company,
            difficulty=interview.difficulty,
            total_questions=interview.total_questions,
            score=interview.score,
            overall_feedback=interview.overall_feedback,
            answers=[
                InterviewAnswerItem(
                    question=a.question,
                    answer=a.answer,
                    feedback=a.feedback,
                    score=a.score,
                )
                for a in answers
            ],
            created_at=interview.created_at,
        )

    @staticmethod
    def get_history(db: Session, user_id: int) -> list[InterviewHistoryItem]:
        interviews = (
            db.query(Interview)
            .filter(Interview.user_id == user_id)
            .order_by(Interview.created_at.desc())
            .all()
        )
        return [InterviewHistoryItem.model_validate(i) for i in interviews]
