from typing import Any

from app.ai.llm_client import llm_client

FEEDBACK_SYSTEM = """You are an interview evaluator for engineering campus placements.
Evaluate the candidate's answer and return ONLY valid JSON:
{
  "score": <integer 0-100>,
  "feedback": "detailed feedback string",
  "clarity": <1-5>,
  "correctness": <1-5>,
  "confidence": <1-5>,
  "technical_depth": <1-5>,
  "communication": <1-5>
}
Be constructive and specific."""


async def evaluate_answer(
    question: str,
    answer: str,
    interview_type: str,
    difficulty: str,
    target_role: str,
) -> dict[str, Any]:
    user_prompt = (
        f"Interview type: {interview_type}\n"
        f"Difficulty: {difficulty}\n"
        f"Target role: {target_role}\n\n"
        f"Question: {question}\n\n"
        f"Candidate answer: {answer}"
    )
    fallback = {
        "score": 70,
        "feedback": "Reasonable answer. Expand with examples and be more specific.",
        "clarity": 3,
        "correctness": 3,
        "confidence": 3,
        "technical_depth": 3,
        "communication": 3,
    }
    return await llm_client.chat_completion_json(FEEDBACK_SYSTEM, user_prompt, fallback)


OVERALL_SYSTEM = """Summarize the full mock interview performance.
Return ONLY valid JSON:
{
  "score": <integer 0-100>,
  "overall_feedback": "summary string",
  "strengths": ["..."],
  "improvements": ["..."]
}"""


async def generate_overall_feedback(
    qa_pairs: list[dict[str, str]],
    interview_type: str,
    target_role: str,
) -> dict[str, Any]:
    lines = []
    for i, pair in enumerate(qa_pairs, 1):
        lines.append(f"Q{i}: {pair['question']}\nA{i}: {pair.get('answer', 'No answer')}\n")
    user_prompt = (
        f"Interview type: {interview_type}\n"
        f"Target role: {target_role}\n\n"
        + "\n".join(lines)
    )
    fallback = {
        "score": 70,
        "overall_feedback": "Decent performance overall. Focus on structure and depth.",
        "strengths": ["Engaged with questions"],
        "improvements": ["Add more technical detail", "Use STAR for behavioral questions"],
    }
    return await llm_client.chat_completion_json(OVERALL_SYSTEM, user_prompt, fallback)
