from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.interview import Interview
from app.models.resume import Resume
from app.models.user import User
from app.schemas.interview import InterviewCreate
from app.services.ai_service import (
    build_resume_context,
    generate_interview_questions,
)
from app.services.question_service import save_interview_questions

def get_user_interview(
    interview_id: int,
    current_user: User,
    db: Session
):
    interview = (
        db.query(Interview)
        .filter(
            Interview.id == interview_id,
            Interview.user_id == current_user.id
        )
        .first()
    )

    if interview is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Interview not found"
        )

    return interview


def create_interview(
    interview_data,
    resume_id: int,
    current_user: User,
    db: Session
):
    resume = (
        db.query(Resume)
        .filter(
            Resume.id == resume_id,
            Resume.user_id == current_user.id
        )
        .first()
    )

    if resume is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found"
        )

    if not resume.ai_analysis:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Resume AI analysis is not available"
        )

    interview = Interview(
        user_id=current_user.id,
        resume_id=resume.id,
        role=interview_data.role,
        difficulty=interview_data.difficulty.value,
        type=interview_data.type.value,
        status="created",
        total_questions=interview_data.total_questions
    )

    try:
        db.add(interview)

        # Get the interview ID without committing
        db.flush()

        resume_context = build_resume_context(
            resume.ai_analysis
        )

        generated_questions = generate_interview_questions(
            role=interview.role,
            difficulty=interview.difficulty,
            interview_type=interview.type,
            resume_context=resume_context,
            total_questions=interview.total_questions
        )

        save_interview_questions(
            interview=interview,
            generated_questions=generated_questions,
            db=db
        )

        db.commit()
        db.refresh(interview)
        interview.questions

    except Exception as e:
        db.rollback()
        raise RuntimeError(
            "Failed to create interview"
        ) from e

    return interview

def get_resume_ai_analysis(
    resume_id: int,
    current_user: User,
    db: Session
):
    resume = (
        db.query(Resume)
        .filter(
            Resume.id == resume_id,
            Resume.user_id == current_user.id
        )
        .first()
    )

    if resume is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found"
        )

    if not resume.ai_analysis:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Resume AI analysis is not available"
        )

    return resume.ai_analysis

def get_interview_resume(
    resume_id: int,
    current_user: User,
    db: Session
):
    resume = (
        db.query(Resume)
        .filter(
            Resume.id == resume_id,
            Resume.user_id == current_user.id
        )
        .first()
    )

    if resume is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found"
        )

    if not resume.ai_analysis:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Resume AI analysis is not available"
        )

    return resume

def generate_questions_for_interview(
    interview: Interview,
    current_user: User,
    db: Session
):
    resume = get_interview_resume(
        resume_id=interview.resume_id,
        current_user=current_user,
        db=db
    )

    resume_context = build_resume_context(
        resume.ai_analysis
    )

    generated_questions = generate_interview_questions(
        role=interview.role,
        difficulty=interview.difficulty,
        interview_type=interview.type,
        resume_context=resume_context,
        total_questions=interview.total_questions
    )

    questions=save_interview_questions(
        interview=interview,
        generated_questions=generated_questions,
        db=db
    )

    return questions