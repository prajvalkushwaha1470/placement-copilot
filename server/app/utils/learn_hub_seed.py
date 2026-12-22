import copy
import json

from sqlalchemy.orm import Session

from app.content.html_from_scratch import HTML_FROM_SCRATCH_COURSE, HTML_LESSONS
from app.models.course import Course
from app.models.exercise import Exercise
from app.models.lesson import Lesson
from app.utils.logger import logger


def _seed_single_course(db: Session, course_data: dict, lessons_data: list[dict]) -> bool:
    """
    Seed one course if it does not already exist.
    Returns True if inserted, False if skipped.
    """
    existing = db.query(Course).filter(Course.slug == course_data["slug"]).first()
    if existing:
        logger.info("Learn Hub seed: course '%s' already exists, skipping", course_data["slug"])
        return False

    course = Course(**course_data)
    db.add(course)
    db.flush()

    for lesson_data_raw in lessons_data:
        lesson_data = copy.deepcopy(lesson_data_raw)
        exercises_data = lesson_data.pop("exercises", [])
        content_json = lesson_data.pop("content_json")

        lesson = Lesson(
            course_id=course.id,
            slug=lesson_data["slug"],
            title=lesson_data["title"],
            summary=lesson_data["summary"],
            order_index=lesson_data["order_index"],
            content_json=json.dumps(content_json),
            starter_code=lesson_data.get("starter_code"),
            estimated_minutes=lesson_data["estimated_minutes"],
        )
        db.add(lesson)
        db.flush()

        for ex_data in exercises_data:
            exercise = Exercise(
                lesson_id=lesson.id,
                exercise_type=ex_data["exercise_type"],
                prompt=ex_data["prompt"],
                choices_json=json.dumps(ex_data["choices_json"])
                if ex_data.get("choices_json") is not None
                else None,
                answer_json=json.dumps(ex_data["answer_json"]),
                explanation=ex_data.get("explanation"),
                difficulty=ex_data.get("difficulty", "easy"),
            )
            db.add(exercise)

    return True


def seed_learn_hub(db: Session) -> None:
    """
    Idempotent seed for Learn Hub course catalog.
    Supports multiple courses.
    """
    # Existing HTML course
    course_catalog = [
        {
            "course": HTML_FROM_SCRATCH_COURSE,
            "lessons": HTML_LESSONS,
        }
    ]

    # New additional courses
    from app.content.learn_hub_catalog import EXTRA_LEARN_HUB_COURSES

    course_catalog.extend(EXTRA_LEARN_HUB_COURSES)

    inserted_count = 0
    for item in course_catalog:
        created = _seed_single_course(db, item["course"], item["lessons"])
        if created:
            inserted_count += 1

    db.commit()
    logger.info("Learn Hub seed completed. New courses inserted: %d", inserted_count)