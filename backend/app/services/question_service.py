from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.interview import Interview
from app.models.question import Question
from app.schemas.interview import GeneratedQuestionResponse


def save_interview_questions(
    interview: Interview,
    generated_questions: GeneratedQuestionResponse,
    db: Session
):
    if len(generated_questions.questions) != interview.total_questions:
        raise RuntimeError(
            "Generated question count does not match interview configuration"
        )

    questions = []

    for generated_question in generated_questions.questions:
        question = Question(
            interview_id=interview.id,
            question=generated_question.question,
            topic=generated_question.topic,
            difficulty=generated_question.difficulty.value,
            order=generated_question.order,
        )

        questions.append(question)

    db.add_all(questions)

    return questions