from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.schemas.course_schema import (
    CourseDetailResponse,
    CourseListItem,
    RecommendedCoursesResponse,
)
from app.schemas.lesson_schema import CourseLessonsResponse
from app.services.course_service import CourseService
from app.services.lesson_service import LessonService

router = APIRouter(prefix="/courses", tags=["Learn Hub - Courses"])


@router.get("", response_model=list[CourseListItem])
def list_courses(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return CourseService.list_courses(db, current_user.id)


@router.get("/recommended", response_model=RecommendedCoursesResponse)
def get_recommended_courses(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    recommendations = CourseService.get_recommended_courses(db, current_user.id)
    return RecommendedCoursesResponse(
        user_target_role=getattr(current_user, "target_role", None),
        user_target_company=getattr(current_user, "target_company", None),
        recommendations=recommendations,
    )


@router.get("/{course_slug}/lessons", response_model=CourseLessonsResponse)
def get_course_lessons(
    course_slug: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = LessonService.list_by_course_slug(db, current_user.id, course_slug)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
    return result


@router.get("/{course_slug}", response_model=CourseDetailResponse)
def get_course(
    course_slug: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    course = CourseService.get_by_slug(db, current_user.id, course_slug)
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
    return course