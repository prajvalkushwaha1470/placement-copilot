from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class LearningSession(Base):
    __tablename__ = "learning_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False, index=True)
    lesson_id = Column(Integer, ForeignKey("lessons.id"), nullable=False, index=True)
    language = Column(String(50), nullable=False, default="english")
    mode = Column(String(50), nullable=False, default="beginner")
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    user = relationship("User", back_populates="learning_sessions")
    course = relationship("Course", back_populates="learning_sessions")
    lesson = relationship("Lesson", back_populates="learning_sessions")
    messages = relationship(
        "LearningMessage",
        back_populates="session",
        cascade="all, delete-orphan",
        order_by="LearningMessage.created_at",
    )
