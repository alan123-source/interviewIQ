from enum import Enum

from pydantic import BaseModel,Field

from typing import List

class InterviewDifficulty(str,Enum):
    easy="easy"
    medium="medium"
    hard="hard"

class InterviewType(str,Enum):
    technical="technical"
    behavoiural="behavioral"
    system_design="system_design"
    codig="coding"

class InterviewCreate(BaseModel):
    role:str=Field(
        min_length=2,
        max_length=100
    )

    difficulty:InterviewDifficulty
    type:InterviewType
    total_questions:int=Field(
        ge=1,
        le=50
    )


class InterviewResponse(BaseModel):
    id:int
    role:str
    difficulty:InterviewDifficulty
    type:InterviewType
    status:str
    total_questions:int

class GeneratedQuestion(BaseModel):
    question:str
    topic:str
    difficulty:InterviewDifficulty
    order:int

class GeneratedQuestionResponse(BaseModel):
    questions:List[GeneratedQuestion]

class GeneratedQuestionItem(BaseModel):
    id: int
    question: str
    topic: str
    difficulty: InterviewDifficulty
    order: int

class InterviewResponse(BaseModel):
    id: int
    role: str
    difficulty: InterviewDifficulty
    type: InterviewType
    status: str
    total_questions: int
    questions: List[GeneratedQuestionItem] = []