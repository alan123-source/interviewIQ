from app.database.db import SessionLocal
from app.models.user import User
from app.models.resume import Resume
from app.models.interview import Interview
from app.models.question import Question


db = SessionLocal()

try:
    user = db.query(User).first()
    resume = db.query(Resume).first()

    if not user:
        print("No user found")
    elif not resume:
        print("No resume found")
    else:
        interview = Interview(
            user_id=user.id,
            resume_id=resume.id,
            role="Backend Developer",
            difficulty="medium",
            type="technical",
            status="created",
            total_questions=2
        )

        db.add(interview)
        db.flush()

        question1 = Question(
            interview_id=interview.id,
            question="What is dependency injection in FastAPI?",
            topic="FastAPI",
            difficulty="medium",
            order=1
        )

        question2 = Question(
            interview_id=interview.id,
            question="How does PostgreSQL indexing improve query performance?",
            topic="PostgreSQL",
            difficulty="medium",
            order=2
        )

        db.add_all([question1, question2])
        db.commit()

        print("Interview ID:", interview.id)
        print("Questions:", len(interview.questions))

        for question in interview.questions:
            print(question.order, question.question)

finally:
    db.close()