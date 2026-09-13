from pydantic import ValidationError

from app.schemas.interview import InterviewCreate,InterviewResponse

# Empty role
try:
    InterviewCreate(
        role="",
        difficulty="medium",
        type="technical",
        total_questions=10
    )
except ValidationError as e:
    print("\nEmpty role rejected:")
    print(e)


# 51 questions
try:
    InterviewCreate(
        role="Backend Developer",
        difficulty="medium",
        type="technical",
        total_questions=51
    )
except ValidationError as e:
    print("\n51 questions rejected:")
    print(e)


# Zero questions
try:
    InterviewCreate(
        role="Backend Developer",
        difficulty="medium",
        type="technical",
        total_questions=0
    )
except ValidationError as e:
    print("\nZero questions rejected:")
    print(e)


# Invalid interview type
try:
    InterviewCreate(
        role="Backend Developer",
        difficulty="medium",
        type="random",
        total_questions=10
    )
except ValidationError as e:
    print("\nInvalid interview type rejected:")
    print(e)

response = InterviewResponse(
    id=1,
    role="Backend Developer",
    difficulty="medium",
    type="technical",
    status="created",
    total_questions=10
)

print("\nValid response:")
print(response)