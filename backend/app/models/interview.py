from sqlalchemy import Column,Integer,String,DateTime,ForeignKey,func
from sqlalchemy.orm import relationship

from app.database.db import Base

class Interview(Base):
    __tablename__="interviews"
    id=Column(
        Integer,
        primary_key=True,
        index=True
    )

    user_id=Column(
        Integer,
        ForeignKey("users.id",ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    resume_id=Column(
        Integer,
        ForeignKey("resumes.id",ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    role=Column(
        String(100),
        nullable=False
    )

    difficulty=Column(
        String(20),
        nullable=False
    )

    type=Column(
        String(30),
        nullable=False
    )

    status=Column(
        String(20),
        nullable=False,
        default="created"
    )

    total_questions=Column(
        Integer,
        nullable=False
    )
    started_at = Column(
        DateTime(timezone=True),
        nullable=True
    )

    completed_at = Column(
        DateTime(timezone=True),
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    user = relationship(
        "User",
        back_populates="interviews"
    )

    resume = relationship(
        "Resume",
        back_populates="interviews"
    )

    questions = relationship(
        "Question",
        back_populates="interview",
        cascade="all,delete-orphan",
        order_by="Question.order"
    )  