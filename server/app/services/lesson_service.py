import json
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.course import Course
from app.models.exercise import Exercise
from app.models.lesson import Lesson
from app.models.lesson_progress import LessonProgress
from app.schemas.exercise_schema import ExerciseListItem, ExerciseSubmitResponse
from app.schemas.lesson_schema import (
    CourseLessonsResponse,
    LessonDetailResponse,
    LessonListItem,
    LessonProgressResponse,
    LessonProgressUpdateRequest,
)


class LessonService:
    @staticmethod
    def _get_or_create_progress(db: Session, user_id: int, lesson_id: int) -> LessonProgress:
        progress = (
            db.query(LessonProgress)
            .filter(LessonProgress.user_id == user_id, LessonProgress.lesson_id == lesson_id)
            .first()
        )
        if not progress:
            progress = LessonProgress(
                user_id=user_id,
                lesson_id=lesson_id,
                status="not_started",
            )
            db.add(progress)
            db.flush()
        return progress

    @staticmethod
    def list_by_course_slug(db: Session, user_id: int, course_slug: str) -> CourseLessonsResponse | None:
        course = db.query(Course).filter(Course.slug == course_slug, Course.is_published.is_(True)).first()
        if not course:
            return None

        lessons = (
            db.query(Lesson)
            .filter(Lesson.course_id == course.id)
            .order_by(Lesson.order_index.asc())
            .all()
        )

        progress_map = {
            p.lesson_id: p
            for p in db.query(LessonProgress)
            .filter(LessonProgress.user_id == user_id, LessonProgress.lesson_id.in_([l.id for l in lessons]))
            .all()
        }

        lesson_items = []
        completed_count = 0
        for lesson in lessons:
            prog = progress_map.get(lesson.id)
            status = prog.status if prog else "not_started"
            if status == "completed":
                completed_count += 1
            lesson_items.append(
                LessonListItem(
                    id=lesson.id,
                    slug=lesson.slug,
                    title=lesson.title,
                    summary=lesson.summary,
                    order_index=lesson.order_index,
                    estimated_minutes=lesson.estimated_minutes,
                    status=status,
                    score=prog.score if prog else None,
                )
            )

        total = len(lessons)
        percent = int((completed_count / total) * 100) if total else 0

        return CourseLessonsResponse(
            course_id=course.id,
            course_slug=course.slug,
            course_title=course.title,
            lessons=lesson_items,
            completed_lessons=completed_count,
            total_lessons=total,
            progress_percent=percent,
        )

    @staticmethod
    def get_by_id(db: Session, user_id: int, lesson_id: int) -> LessonDetailResponse | None:
        lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
        if not lesson:
            return None

        course = db.query(Course).filter(Course.id == lesson.course_id).first()
        progress = LessonService._get_or_create_progress(db, user_id, lesson.id)
        progress.last_opened_at = datetime.now(timezone.utc)
        if progress.status == "not_started":
            progress.status = "in_progress"
        db.commit()
        db.refresh(progress)

        content = json.loads(lesson.content_json or "{}")

        return LessonDetailResponse(
            id=lesson.id,
            course_id=lesson.course_id,
            course_slug=course.slug if course else "",
            course_title=course.title if course else "",
            slug=lesson.slug,
            title=lesson.title,
            summary=lesson.summary,
            order_index=lesson.order_index,
            content=content,
            starter_code=lesson.starter_code,
            estimated_minutes=lesson.estimated_minutes,
            status=progress.status,
            score=progress.score,
            created_at=lesson.created_at,
        )

    @staticmethod
    def update_progress(
        db: Session,
        user_id: int,
        lesson_id: int,
        payload: LessonProgressUpdateRequest,
    ) -> LessonProgressResponse | None:
        lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
        if not lesson:
            return None

        progress = LessonService._get_or_create_progress(db, user_id, lesson_id)
        progress.status = payload.status
        progress.last_opened_at = datetime.now(timezone.utc)

        if payload.score is not None:
            progress.score = payload.score

        if payload.status == "completed":
            progress.completed_at = datetime.now(timezone.utc)
        elif payload.status != "completed":
            progress.completed_at = None

        db.commit()
        db.refresh(progress)

        return LessonProgressResponse(
            lesson_id=progress.lesson_id,
            status=progress.status,
            score=progress.score,
            last_opened_at=progress.last_opened_at,
            completed_at=progress.completed_at,
        )

    @staticmethod
    def get_exercises(db: Session, lesson_id: int) -> list[ExerciseListItem]:
        exercises = (
            db.query(Exercise)
            .filter(Exercise.lesson_id == lesson_id)
            .order_by(Exercise.id.asc())
            .all()
        )
        result = []
        for ex in exercises:
            choices = json.loads(ex.choices_json) if ex.choices_json else None
            result.append(
                ExerciseListItem(
                    id=ex.id,
                    exercise_type=ex.exercise_type,
                    prompt=ex.prompt,
                    choices=choices,
                    difficulty=ex.difficulty,
                )
            )
        return result

    @staticmethod
    def submit_exercise(
        db: Session,
        user_id: int,
        lesson_id: int,
        exercise_id: int,
        answer: object,
    ) -> ExerciseSubmitResponse | None:
        exercise = (
            db.query(Exercise)
            .filter(Exercise.id == exercise_id, Exercise.lesson_id == lesson_id)
            .first()
        )
        if not exercise:
            return None

        correct_answer = json.loads(exercise.answer_json or "null")
        is_correct = LessonService._check_answer(exercise.exercise_type, answer, correct_answer)

        if is_correct:
            progress = LessonService._get_or_create_progress(db, user_id, lesson_id)
            if progress.score is None:
                progress.score = 100 if is_correct else 0
            db.commit()

        return ExerciseSubmitResponse(
            exercise_id=exercise.id,
            is_correct=is_correct,
            explanation=exercise.explanation,
            correct_answer=correct_answer if not is_correct else None,
        )

    @staticmethod
    def _check_answer(exercise_type: str, submitted: object, correct: object) -> bool:
        if exercise_type == "mcq":
            return submitted == correct
        if exercise_type == "code":
            if isinstance(submitted, str) and isinstance(correct, str):
                return submitted.strip().lower() == correct.strip().lower()
            return submitted == correct
        if exercise_type == "short_answer":
            if isinstance(submitted, str) and isinstance(correct, str):
                return submitted.strip().lower() == correct.strip().lower()
            return str(submitted).strip().lower() == str(correct).strip().lower()
        return submitted == correct

    @staticmethod
    def get_content_excerpt(lesson: Lesson, max_len: int = 1500) -> str:
        content = json.loads(lesson.content_json or "{}")
        parts = [content.get("intro", "")]
        for section in content.get("sections", []):
            if section.get("type") == "explanation":
                parts.append(section.get("content", ""))
            elif section.get("type") == "example":
                parts.append(section.get("explanation", ""))
        text = "\n".join(p for p in parts if p)
        return text[:max_len]
