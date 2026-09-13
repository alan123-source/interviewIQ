from google import genai

from app.core.config import GEMINI_API_KEY
from app.schemas.interview import GeneratedQuestionResponse
from app.schemas.resume import ResumeAIData

client=genai.Client(
    api_key=GEMINI_API_KEY
)

def generate_ai_response(prompt:str)->str:
    try:
        response=client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("AI returned an empty response")
        return response.text
    
    except Exception as e:
        raise RuntimeError(
            f"AI generation failed:{str(e)}"
        ) from e
    
def build_interview_prompt(
    role: str,
    difficulty: str,
    interview_type: str,
    resume_context: str,
    total_questions: int
) -> str:

    prompt = f"""
You are an experienced technical interviewer.

Your task is to generate interview questions for a candidate.

Interview configuration:
- Role: {role}
- Difficulty: {difficulty}
- Interview type: {interview_type}
- Number of questions: {total_questions}

Candidate resume context:
{resume_context}

Instructions:
1. Generate questions relevant to the specified role.
2. Match the requested difficulty level.
3. Match the requested interview type.
4. Use the candidate's resume context to make questions relevant to their background.
5. Avoid questions unrelated to the candidate's role or skills.
6. Do not provide answers.
7. Do not provide explanations.
8. Return the questions using the required JSON structure.
9. Return exactly the requested number of questions.
10. Do not repeat or create duplicate questions.
11. Do not invent candidate experience or skills that are not present in the resume context.
12. Each item must be a clear, standalone interview question.
13. Do not include answers, hints, explanations, or evaluation criteria.
14. Ensure the questions match the requested difficulty level.
15. Return a JSON object containing a "questions" array.
16. Each question must contain "question", "topic", "difficulty", and "order".
17. The "order" field must start at 1 and increase sequentially.
18. Prioritize questions based on the candidate's actual technical skills,
    tools, concepts, projects, and experience.
19. When asking resume-specific questions, only reference information
    explicitly present in the resume context.
20. Do not assume the candidate has professional experience with a
    technology merely because it is commonly used for the specified role.
21. Questions may test general knowledge relevant to the role even if
    the exact technology is not listed in the resume.
22. Maintain a balance between resume-based questions and role-based
    technical questions.
"""

    return prompt

def generate_interview_questions(
    role: str,
    difficulty: str,
    interview_type: str,
    resume_context: str,
    total_questions: int
) -> GeneratedQuestionResponse:

    prompt = build_interview_prompt(
        role=role,
        difficulty=difficulty,
        interview_type=interview_type,
        resume_context=resume_context,
        total_questions=total_questions
    )

    try:

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config={
                "response_mime_type": "application/json"
            }
        )

        if not response.text:
            raise RuntimeError("AI returned an empty response")

        result=GeneratedQuestionResponse.model_validate_json(
            response.text
        )

        return validate_generated_questions(
            result=result,
            expected_count=total_questions,
            expected_difficulty=difficulty
        )

    except Exception as e:
        raise RuntimeError(
            f"failed to generate structured interview questions:{str(e)}"
        ) from e

def build_resume_context(ai_analysis: dict) -> str:
    resume_data = ResumeAIData.model_validate(ai_analysis)

    context = []

    if resume_data.summary:
        context.append(
            f"Summary:\n{resume_data.summary}"
        )

    if resume_data.technical_skills:
        context.append(
            "Technical Skills:\n"
            + ", ".join(resume_data.technical_skills)
        )

    if resume_data.tools:
        context.append(
            "Tools:\n"
            + ", ".join(resume_data.tools)
        )

    if resume_data.concepts:
        context.append(
            "Technical Concepts:\n"
            + ", ".join(resume_data.concepts)
        )

    if resume_data.experience:
        context.append(
            "Experience:\n"
            + "\n".join(
                str(item.model_dump())
                for item in resume_data.experience
            )
        )

    if resume_data.projects:
        context.append(
            "Projects:\n"
            + "\n".join(
                str(item.model_dump())
                for item in resume_data.projects
            )
        )

    if resume_data.education:
        context.append(
            "Education:\n"
            + "\n".join(
                str(item.model_dump())
                for item in resume_data.education
            )
        )

    if resume_data.certifications:
        context.append(
            "Certifications:\n"
            + ", ".join(resume_data.certifications)
        )

    if resume_data.achievements:
        context.append(
            "Achievements:\n"
            + ", ".join(resume_data.achievements)
        )

    return "\n\n".join(context)

def validate_generated_questions(
    result: GeneratedQuestionResponse,
    expected_count: int,
    expected_difficulty: str
) -> GeneratedQuestionResponse:

    questions = result.questions

    # Rule 1: Exact question count
    if len(questions) != expected_count:
        raise RuntimeError(
            f"AI generated {len(questions)} questions, "
            f"expected {expected_count}"
        )

    # Rule 2: Sequential ordering
    expected_orders = list(range(1, expected_count + 1))
    actual_orders = [question.order for question in questions]

    if actual_orders != expected_orders:
        raise RuntimeError(
            "AI question ordering is invalid"
        )

    # Rule 3 and 4: Non-empty question and topic
    for question in questions:

        if not question.question.strip():
            raise RuntimeError(
                f"Question {question.order} is empty"
            )

        if not question.topic.strip():
            raise RuntimeError(
                f"Question {question.order} has an empty topic"
            )

    # Rule 5: Difficulty consistency
    for question in questions:

        if question.difficulty.value != expected_difficulty:
            raise RuntimeError(
                f"Question {question.order} has difficulty "
                f"{question.difficulty.value}, "
                f"expected {expected_difficulty}"
            )

    # Rule 6: Duplicate detection
    normalized_questions = [
        question.question.strip().lower()
        for question in questions
    ]

    if len(normalized_questions) != len(set(normalized_questions)):
        raise RuntimeError(
            "AI generated duplicate questions"
        )

    return result