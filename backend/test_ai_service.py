from app.services.ai_service import (
    build_interview_prompt,
    generate_ai_response
)


prompt = build_interview_prompt(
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

print("Generated Prompt:")
print(prompt)


response = generate_ai_response(prompt)

print("\nAI Response:")
print(response)