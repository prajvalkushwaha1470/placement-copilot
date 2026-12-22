from sqlalchemy.orm import Session

from app.ai.tutor_engine import generate_tutor_response
from app.models.course import Course
from app.models.learning_message import LearningMessage
from app.models.learning_session import LearningSession
from app.models.lesson import Lesson
from app.models.user import User
from app.schemas.learning_schema import (
    LearningMessageCreateRequest,
    LearningMessageResponse,
    LearningRecommendationItem,
    LearningSessionCreateRequest,
    LearningSessionResponse,
)
from app.services.lesson_service import LessonService


class LearningService:
    @staticmethod
    def create_session(
        db: Session,
        user: User,
        payload: LearningSessionCreateRequest,
    ) -> LearningSessionResponse | None:
        course = db.query(Course).filter(Course.id == payload.course_id).first()
        lesson = (
            db.query(Lesson)
            .filter(Lesson.id == payload.lesson_id, Lesson.course_id == payload.course_id)
            .first()
        )
        if not course or not lesson:
            return None

        session = LearningSession(
            user_id=user.id,
            course_id=course.id,
            lesson_id=lesson.id,
            language=payload.language,
            mode=payload.mode,
        )
        db.add(session)
        db.flush()

        # NEW: auto welcome message
        welcome_text = LearningService._build_welcome_message(
            course_title=course.title,
            lesson_title=lesson.title,
            lesson_summary=lesson.summary,
            language=payload.language,
            mode=payload.mode,
        )

        welcome_msg = LearningMessage(
            session_id=session.id,
            role="assistant",
            content=welcome_text,
        )
        db.add(welcome_msg)

        db.commit()
        db.refresh(session)

        return LearningService._to_response(db, session)

    @staticmethod
    async def send_message(
        db: Session,
        user: User,
        session_id: int,
        payload: LearningMessageCreateRequest,
    ) -> LearningSessionResponse | None:
        session = (
            db.query(LearningSession)
            .filter(LearningSession.id == session_id, LearningSession.user_id == user.id)
            .first()
        )
        if not session:
            return None

        course = db.query(Course).filter(Course.id == session.course_id).first()
        lesson = db.query(Lesson).filter(Lesson.id == session.lesson_id).first()
        if not course or not lesson:
            return None

        user_msg = LearningMessage(
            session_id=session.id,
            role="user",
            content=payload.content,
        )
        db.add(user_msg)
        db.flush()

        # pull existing session history
        history = [{"role": m.role, "content": m.content} for m in session.messages]
        history.append({"role": "user", "content": payload.content})

        excerpt = LessonService.get_content_excerpt(lesson)
        assistant_text = await generate_tutor_response(
            course_title=course.title,
            lesson_title=lesson.title,
            lesson_summary=lesson.summary,
            lesson_content_excerpt=excerpt,
            user_message=payload.content,
            language=session.language,
            mode=session.mode,
            chat_history=history[-10:],  # keep recent context only
        )

        assistant_msg = LearningMessage(
            session_id=session.id,
            role="assistant",
            content=assistant_text,
        )
        db.add(assistant_msg)
        db.commit()
        db.refresh(session)

        return LearningService._to_response(db, session)

    @staticmethod
    def get_session(db: Session, user_id: int, session_id: int) -> LearningSessionResponse | None:
        session = (
            db.query(LearningSession)
            .filter(LearningSession.id == session_id, LearningSession.user_id == user_id)
            .first()
        )
        if not session:
            return None
        return LearningService._to_response(db, session)

    @staticmethod
    def _to_response(db: Session, session: LearningSession) -> LearningSessionResponse:
        course = db.query(Course).filter(Course.id == session.course_id).first()
        lesson = db.query(Lesson).filter(Lesson.id == session.lesson_id).first()

        messages = [
            LearningMessageResponse(
                id=m.id,
                role=m.role,
                content=m.content,
                created_at=m.created_at,
            )
            for m in session.messages
        ]

        recommendations = LearningService._build_recommendations(
            db=db,
            course_id=session.course_id,
            lesson_id=session.lesson_id,
            mode=session.mode,
        )

        return LearningSessionResponse(
            id=session.id,
            course_id=session.course_id,
            lesson_id=session.lesson_id,
            language=session.language,
            mode=session.mode,
            created_at=session.created_at,
            messages=messages,
            course_title=course.title if course else "",
            lesson_title=lesson.title if lesson else "",
            starter_prompts=LearningService._starter_prompts(session.mode),
            recommendations=recommendations,
        )

    @staticmethod
    def _starter_prompts(mode: str) -> list[str]:
        base = [
            "Explain this lesson in simple words",
            "Give me one real-world example",
            "What are the key points I should remember?",
        ]

        if mode == "interview":
            return [
                "Ask me 5 interview questions from this lesson",
                "How can this topic be asked in interviews?",
                "Give a strong interview answer example",
            ]
        if mode == "revision":
            return [
                "Summarize this lesson in short notes",
                "Give me a quick revision checklist",
                "Test me with 5 MCQs",
            ]
        if mode == "detailed":
            return [
                "Explain this lesson in depth",
                "Show me a more advanced example",
                "Compare common mistakes and best practices",
            ]
        return base

    @staticmethod
    def _build_welcome_message(
        course_title: str,
        lesson_title: str,
        lesson_summary: str,
        language: str,
        mode: str,
    ) -> str:
        if language == "hindi":
            return (
                f"Namaste! Main tumhara AI tutor hoon. Hum **{course_title}** ke lesson "
                f"**{lesson_title}** par kaam kar rahe hain.\n\n"
                f"Lesson focus: {lesson_summary}\n\n"
                f"Tum mujhse bol sakte ho:\n"
                f"- is lesson ko simple samjhao\n"
                f"- examples do\n"
                f"- interview questions banao\n"
                f"- MCQ test lo"
            )

        if language == "hinglish":
            return (
                f"Hey! Main tumhara AI tutor hoon 🚀\n"
                f"Aaj hum **{course_title} → {lesson_title}** kar rahe hain.\n\n"
                f"Focus: {lesson_summary}\n\n"
                f"Tum mujhse pooch sakte ho:\n"
                f"- beginner wali explanation\n"
                f"- real-world example\n"
                f"- interview me kaise poochte hain\n"
                f"- short notes / MCQ test"
            )

        # english
        return (
            f"Hi! I'm your AI tutor for **{course_title}**.\n\n"
            f"Current lesson: **{lesson_title}**\n"
            f"Focus: {lesson_summary}\n\n"
            f"You can ask me to:\n"
            f"- explain the lesson simply\n"
            f"- give examples\n"
            f"- generate interview questions\n"
            f"- test you with MCQs"
        )

    @staticmethod
    def _build_recommendations(
        db: Session,
        course_id: int,
        lesson_id: int,
        mode: str,
    ) -> list[LearningRecommendationItem]:
        lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
        if not lesson:
            return []

        lessons = (
            db.query(Lesson)
            .filter(Lesson.course_id == course_id)
            .order_by(Lesson.order_index.asc())
            .all()
        )

        current_index = next((i for i, l in enumerate(lessons) if l.id == lesson_id), None)
        next_lesson = None
        if current_index is not None and current_index + 1 < len(lessons):
            next_lesson = lessons[current_index + 1]

        recommendations: list[LearningRecommendationItem] = []

        if next_lesson:
            recommendations.append(
                LearningRecommendationItem(
                    title=f"Next lesson: {next_lesson.title}",
                    description=next_lesson.summary,
                    action=f"Open lesson {next_lesson.slug}",
                )
            )

        if mode == "interview":
            recommendations.append(
                LearningRecommendationItem(
                    title="Interview practice",
                    description="Ask the tutor to generate interview questions from this lesson.",
                    action="Ask: 'Give me 5 interview questions from this lesson.'",
                )
            )
        elif mode == "revision":
            recommendations.append(
                LearningRecommendationItem(
                    title="Quick revision",
                    description="Revise this lesson using short notes and self-test questions.",
                    action="Ask: 'Summarize this lesson and test me with MCQs.'",
                )
            )
        else:
            recommendations.append(
                LearningRecommendationItem(
                    title="Practice this topic",
                    description="Use the Try It editor and exercises to reinforce the lesson.",
                    action="Complete the exercises and ask for another example.",
                )
            )

        recommendations.append(
            LearningRecommendationItem(
                title="Strengthen retention",
                description="Teach the concept back in your own words or ask the tutor to quiz you.",
                action="Ask: 'Take a quiz on this lesson.'",
            )
        )

        return recommendations