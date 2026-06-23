from typing import Any

from app.ai.llm_client import llm_client

STUDY_PLAN_SYSTEM = """You are a campus placement study plan coach for engineering students.
Create a personalized weekly study plan and return ONLY valid JSON:
{
  "weeks": [
    {
      "week": 1,
      "focus": "main focus area",
      "tasks": ["daily/weekly task", ...],
      "coding_goals": ["..."],
      "aptitude_goals": ["..."],
      "interview_goals": ["..."]
    }
  ],
  "summary": "overall plan summary"
}
Make tasks realistic based on hours available per day."""


async def generate_study_plan(
    target_company: str,
    target_role: str,
    weak_topics: list[str],
    hours_per_day: int,
    duration_weeks: int,
    skill_level: str,
) -> dict[str, Any]:
    topics = ", ".join(weak_topics) if weak_topics else "general DSA and aptitude"
    user_prompt = (
        f"Create a {duration_weeks}-week study plan.\n"
        f"Target company: {target_company}\n"
        f"Target role: {target_role}\n"
        f"Weak topics: {topics}\n"
        f"Hours per day: {hours_per_day}\n"
        f"Skill level: {skill_level}"
    )
    fallback = {
        "weeks": [
            {
                "week": w,
                "focus": f"Week {w} preparation",
                "tasks": [f"Study for {hours_per_day} hours daily"],
                "coding_goals": ["Practice DSA problems"],
                "aptitude_goals": ["Solve aptitude sets"],
                "interview_goals": ["Mock interview practice"],
            }
            for w in range(1, duration_weeks + 1)
        ],
        "summary": "Configure OPENAI_API_KEY for personalized AI-generated plans.",
    }
    return await llm_client.chat_completion_json(STUDY_PLAN_SYSTEM, user_prompt, fallback)
