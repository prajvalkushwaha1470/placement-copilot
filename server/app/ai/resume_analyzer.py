from typing import Any

from app.ai.llm_client import llm_client

RESUME_SYSTEM_PROMPT = """You are an expert campus placement resume reviewer for engineering students in India.
Analyze the resume text and return ONLY valid JSON with this exact structure:
{
  "score": <integer 0-100>,
  "strengths": ["..."],
  "weaknesses": ["..."],
  "missing_skills": ["..."],
  "ats_issues": ["..."],
  "project_feedback": ["..."],
  "summary": "..."
}
Be specific, actionable, and placement-focused."""


async def analyze_resume(resume_text: str, target_role: str | None = None) -> dict[str, Any]:
    role_hint = f" Target role: {target_role}." if target_role else ""
    user_prompt = f"Analyze this resume.{role_hint}\n\n--- RESUME ---\n{resume_text[:12000]}"
    fallback = {
        "score": 65,
        "strengths": ["Basic structure present"],
        "weaknesses": ["Needs more detail"],
        "missing_skills": [],
        "ats_issues": [],
        "project_feedback": [],
        "summary": "Resume analysis unavailable — configure OPENAI_API_KEY for full analysis.",
    }
    return await llm_client.chat_completion_json(RESUME_SYSTEM_PROMPT, user_prompt, fallback)
