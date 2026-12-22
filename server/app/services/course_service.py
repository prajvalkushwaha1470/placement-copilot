from sqlalchemy.orm import Session

from app.models.course import Course
from app.models.lesson import Lesson
from app.models.lesson_progress import LessonProgress
from app.models.user import User
from app.schemas.course_schema import CourseListItem, CourseDetailResponse


class CourseService:
    @staticmethod
    def _recommendation_map_for_user(user: User) -> dict[str, str]:
        """
        Safe recommendation generator.
        Works even if target_role / skill_level do not exist in User model.
        """
        target_role = getattr(user, "target_role", None)
        skill_level = getattr(user, "skill_level", None)

        recommendations: dict[str, str] = {}

        # Role-based recommendations
        if target_role:
            role = str(target_role).lower()

            if "frontend" in role:
                recommendations["html-from-scratch"] = "Recommended for frontend preparation."

            if "software" in role or "developer" in role or "sde" in role:
                recommendations["c-basics"] = "Good foundation for coding interviews."
                recommendations["cpp-basics"] = "Useful for problem solving and DSA."
                recommendations["dsa-arrays"] = "Important for coding rounds."
                recommendations["oops"] = "Frequently asked in interviews."
                recommendations["dbms"] = "Core CS subject for placements."
                recommendations["operating-systems"] = "Important for technical interviews."

        # Skill-level recommendations
        if skill_level:
            level = str(skill_level).lower()

            if level in ["beginner", "basic"]:
                recommendations.setdefault("html-from-scratch", "Start here if you are a beginner.")
                recommendations.setdefault("c-basics", "Good beginner-friendly programming course.")
                recommendations.setdefault("cpp-basics", "Helps build coding fundamentals.")

        return recommendations

    @staticmethod
    def list_courses(db: Session, user_id: int) -> list[CourseListItem]:
        courses = (
            db.query(Course)
            .filter(Course.is_published.is_(True))
            .order_by(Course.id.asc())
            .all()
        )

        user = db.query(User).filter(User.id == user_id).first()
        recommendation_map = CourseService._recommendation_map_for_user(user) if user else {}

        course_items = []

        for course in courses:
            lessons = db.query(Lesson).filter(Lesson.course_id == course.id).all()
            lesson_ids = [lesson.id for lesson in lessons]

            progress_rows = []
            if lesson_ids:
                progress_rows = (
                    db.query(LessonProgress)
                    .filter(
                        LessonProgress.user_id == user_id,
                        LessonProgress.lesson_id.in_(lesson_ids),
                    )
                    .all()
                )

            progress_map = {row.lesson_id: row for row in progress_rows}
            completed_lessons = sum(
                1
                for lesson in lessons
                if lesson.id in progress_map and progress_map[lesson.id].status == "completed"
            )

            lesson_count = len(lessons)
            progress_percent = int((completed_lessons / lesson_count) * 100) if lesson_count else 0

            course_items.append(
                CourseListItem(
                    id=course.id,
                    slug=course.slug,
                    title=course.title,
                    description=course.description,
                    category=course.category,
                    level=course.level,
                    estimated_hours=course.estimated_hours,
                    lesson_count=lesson_count,
                    completed_lessons=completed_lessons,
                    progress_percent=progress_percent,
                    recommended_reason=recommendation_map.get(course.slug),
                    is_published=course.is_published,
                    created_at=course.created_at,
                )
            )

        return course_items

    @staticmethod
    def get_by_slug(db: Session, user_id: int, slug: str) -> CourseDetailResponse | None:
        course = (
            db.query(Course)
            .filter(Course.slug == slug, Course.is_published.is_(True))
            .first()
        )
        if not course:
            return None

        lessons = db.query(Lesson).filter(Lesson.course_id == course.id).all()
        lesson_ids = [lesson.id for lesson in lessons]

        progress_rows = []
        if lesson_ids:
            progress_rows = (
                db.query(LessonProgress)
                .filter(
                    LessonProgress.user_id == user_id,
                    LessonProgress.lesson_id.in_(lesson_ids),
                )
                .all()
            )

        completed_lessons = sum(1 for row in progress_rows if row.status == "completed")
        lesson_count = len(lessons)
        progress_percent = int((completed_lessons / lesson_count) * 100) if lesson_count else 0

        return CourseDetailResponse(
            id=course.id,
            slug=course.slug,
            title=course.title,
            description=course.description,
            category=course.category,
            level=course.level,
            estimated_hours=course.estimated_hours,
            lesson_count=lesson_count,
            completed_lessons=completed_lessons,
            progress_percent=progress_percent,
            is_published=course.is_published,
            created_at=course.created_at,
        )