from pydantic import ValidationError

from app.schemas.interview import (
    GeneratedQuestion,
    GeneratedQuestionResponse,
)

from app.services.ai_service import generate_interview_questions

print("Test 1: Valid GeneratedQuestion")

question = GeneratedQuestion(
    question="How does FastAPI handle asynchronous requests?",
    topic="FastAPI",
    difficulty="medium",
    order=1,
)

assert question.question == "How does FastAPI handle asynchronous requests?"
assert question.topic == "FastAPI"
assert question.difficulty == "medium"
assert question.order == 1

print("PASSED")


print("\nTest 2: Invalid difficulty")

try:
    GeneratedQuestion(
        question="Test question",
        topic="FastAPI",
        difficulty="super-hard",
        order=1,
    )

    print("FAILED - Invalid difficulty was accepted")

except ValidationError:
    print("PASSED - Invalid difficulty rejected")


print("\nTest 3: GeneratedQuestionResponse")

response = GeneratedQuestionResponse(
    questions=[
        {
            "question": "How does FastAPI work?",
            "topic": "FastAPI",
            "difficulty": "medium",
            "order": 1,
        },
        {
            "question": "How does PostgreSQL indexing work?",
            "topic": "PostgreSQL",
            "difficulty": "medium",
            "order": 2,
        },
    ]
)

assert len(response.questions) == 2
assert response.questions[0].order == 1
assert response.questions[1].order == 2

print("PASSED")


print("\nAll schema tests passed! ✅")



result = generate_interview_questions(
    role="Backend Developer",
    difficulty="medium",
    interview_type="technical",
    resume_context="""
Python
FastAPI
PostgreSQL
Docker
REST APIs
""",
    total_questions=5
)


print("Structured AI Response:")
print(result.model_dump_json(indent=2))


print("\nNumber of questions:", len(result.questions))

for question in result.questions:
    print(
        f"{question.order}. "
        f"[{question.topic}] "
        f"{question.question}"
    )


assert len(result.questions) == 5

for question in result.questions:
    assert question.question
    assert question.topic
    assert question.difficulty == "medium"
    assert question.order >= 1

print("\nStructured AI test passed! ✅")