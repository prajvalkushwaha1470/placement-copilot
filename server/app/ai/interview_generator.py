from typing import Any

from app.ai.llm_client import llm_client

INTERVIEW_GEN_SYSTEM = """You are a campus placement interview coach.
Generate realistic interview questions and return ONLY valid JSON:
{
  "questions": ["question 1", "question 2", ...]
}
Questions should match the interview type, difficulty, role, and company context."""


async def generate_interview_questions(
    interview_type: str,
    difficulty: str,
    target_role: str,
    target_company: str | None,
    count: int = 5,
) -> list[str]:
    company = target_company or "a top tech company"
    user_prompt = (
        f"Generate {count} {difficulty} {interview_type} interview questions "
        f"for the role '{target_role}' at {company}."
    )
    fallback = {
        "questions": [
            "Tell me about yourself.",
            "Why do you want to join our company?",
            "Describe a project you're proud of.",
            "How do you handle tight deadlines?",
            "Where do you see yourself in 3 years?",
        ][:count]
    }
    result = await llm_client.chat_completion_json(INTERVIEW_GEN_SYSTEM, user_prompt, fallback)
    questions = result.get("questions", fallback["questions"])
    return [str(q) for q in questions[:count]]
