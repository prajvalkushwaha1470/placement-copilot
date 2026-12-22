from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.core.database import Base


class Lesson(Base):
    __tablename__ = "lessons"

    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False, index=True)
    slug = Column(String(255), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    summary = Column(Text, nullable=False)
    order_index = Column(Integer, nullable=False, default=0)
    content_json = Column(Text, nullable=False)
    starter_code = Column(Text, nullable=True)
    estimated_minutes = Column(Integer, nullable=False, default=15)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    course = relationship("Course", back_populates="lessons")
    exercises = relationship(
        "Exercise",
        back_populates="lesson",
        cascade="all, delete-orphan",
    )
    progress_records = relationship("LessonProgress", back_populates="lesson")
    learning_sessions = relationship("LearningSession", back_populates="lesson")
