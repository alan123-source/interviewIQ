from app.services.ai_service import build_resume_context


sample_analysis = {
    "personal_info": {
        "name": "Test Candidate",
        "email": "test@example.com"
    },
    "summary": "Backend developer with experience building APIs.",
    "technical_skills": [
        "Python",
        "FastAPI",
        "PostgreSQL"
    ],
    "tools": [
        "Docker",
        "Git"
    ],
    "concepts": [
        "REST APIs",
        "OOP",
        "Authentication"
    ],
    "education": [],
    "experience": [],
    "projects": [],
    "certifications": [
        "AWS Certified Cloud Practitioner"
    ],
    "achievements": [
        "Hackathon finalist"
    ]
}


context = build_resume_context(sample_analysis)

print("Generated Resume Context:")
print(context)

assert "Backend developer" in context
assert "Python" in context
assert "FastAPI" in context
assert "PostgreSQL" in context
assert "Docker" in context
assert "REST APIs" in context
assert "AWS Certified Cloud Practitioner" in context
assert "Hackathon finalist" in context

# Personal information should not be included
assert "test@example.com" not in context
assert "Test Candidate" not in context

print("\nResume context test passed! ✅")