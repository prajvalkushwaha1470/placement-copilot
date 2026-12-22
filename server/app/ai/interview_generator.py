from typing import Any

from app.ai.llm_client import llm_client

INTERVIEW_GEN_SYSTEM = """
You are an expert campus placement interviewer for software engineering roles in India.

Return ONLY valid JSON in this exact format:
{
  "questions": [
    "question 1",
    "question 2",
    "question 3"
  ]
}

Rules:
- Questions must be interview questions only, not answers.
- Keep questions concise and realistic.
- Match the role, difficulty, interview type, and company context.
- If interview type is "technical", ask DSA, OOPs, DBMS, OS, CN, web/backend/project questions.
- If interview type is "hr", ask behavioral, motivation, teamwork, conflict, strengths/weaknesses questions.
- If interview type is "mixed", return a balanced mix of technical + HR questions.
- Prefer campus-placement style questions for B.Tech / engineering students.
"""


async def generate_interview_questions(
    interview_type: str,
    difficulty: str,
    target_role: str,
    target_company: str | None,
    count: int = 5,
) -> list[str]:
    company = target_company.strip() if target_company else "a product-based tech company"
    role = target_role.strip() if target_role else "Software Engineer"

    # normalize values
    interview_type = (interview_type or "mixed").strip().lower()
    difficulty = (difficulty or "medium").strip().lower()

    user_prompt = f"""
Generate {count} interview questions.

Context:
- Interview type: {interview_type}
- Difficulty: {difficulty}
- Target role: {role}
- Target company: {company}

Important:
- Return exactly {count} questions.
- Do not add explanations.
- Do not add numbering.
- Questions should be useful for campus placement interview practice.
"""

    fallback = {
        "questions": [
            "Tell me about yourself.",
            "Why do you want to work in this role?",
            "Explain one project you have built and the challenges you faced.",
            "What are your strengths and one area you are improving?",
            "How do you approach solving a coding problem before writing code?",
        ][:count]
    }

    result = await llm_client.chat_completion_json(
        INTERVIEW_GEN_SYSTEM,
        user_prompt,
        fallback,
    )

    questions = result.get("questions", fallback["questions"])

    if not isinstance(questions, list) or not questions:
        return fallback["questions"]

    cleaned_questions = [
        str(q).strip()
        for q in questions
        if str(q).strip()
    ]

    return cleaned_questions[:count] if cleaned_questions else fallback["questions"]