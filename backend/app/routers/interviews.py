from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.schemas.interview import InterviewCreate, InterviewResponse
from app.services.interview_service import (get_user_interview,create_interview as create_interview_service)


router = APIRouter(
    prefix="/interviews",
    tags=["Interviews"]
)


@router.post(
    "",
    response_model=InterviewResponse,
    status_code=status.HTTP_201_CREATED
)
def create_interview_endpoint(
    interview_data: InterviewCreate,
    resume_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return create_interview_service(
        interview_data=interview_data,
        resume_id=resume_id,
        current_user=current_user,
        db=db
    )

@router.get(
    "/{interview_id}",
    response_model=InterviewResponse
)
def get_interview(
    interview_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return get_user_interview(
        interview_id=interview_id,
        current_user=current_user,
        db=db
    )