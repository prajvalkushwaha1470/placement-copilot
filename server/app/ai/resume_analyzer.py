from typing import Any

from app.ai.llm_client import llm_client

RESUME_SYSTEM_PROMPT = """
You are an expert campus placement resume reviewer for engineering students in India.

Your task is to analyze the uploaded text and determine whether it is actually a resume.

IMPORTANT RULE:
If the uploaded text is NOT a real resume (for example: a certificate, marksheet, single-page award, screenshot, admit card, or unrelated document), then:
- give a very low score (0-25)
- clearly mention that this is not a proper resume
- explain what is missing from a real resume

Return ONLY valid JSON in this exact structure:
{
  "score": <integer 0-100>,
  "strengths": ["..."],
  "weaknesses": ["..."],
  "missing_skills": ["..."],
  "ats_issues": ["..."],
  "project_feedback": ["..."],
  "summary": "..."
}

Scoring rules:
- 0-25: not a resume / unusable for placement
- 26-45: very weak resume
- 46-65: average resume
- 66-80: good resume
- 81-100: strong placement-ready resume

For a proper software placement resume, check for:
- name + contact info
- education
- technical skills
- projects
- experience / internships (if any)
- achievements / coding profiles / certifications
- ATS-friendly formatting
- measurable impact

Be specific, actionable, and placement-focused.
"""


async def analyze_resume(resume_text: str, target_role: str | None = None) -> dict[str, Any]:
    role_hint = f" Target role: {target_role}." if target_role else ""

    user_prompt = (
        f"Analyze this uploaded document as a placement resume.{role_hint}\n\n"
        f"--- DOCUMENT TEXT START ---\n"
        f"{resume_text[:12000]}\n"
        f"--- DOCUMENT TEXT END ---"
    )

    fallback = {
        "score": 15,
        "strengths": ["Document was uploaded successfully"],
        "weaknesses": [
            "This does not appear to be a proper resume",
            "Missing education, projects, technical skills, and resume structure"
        ],
        "missing_skills": ["Projects", "Technical skills", "Resume summary", "ATS-friendly structure"],
        "ats_issues": ["Uploaded file is not a standard placement resume"],
        "project_feedback": ["Create a proper one-page resume before analysis"],
        "summary": "This uploaded file does not appear to be a real resume. Upload a proper ATS-friendly resume for meaningful analysis.",
    }

    return await llm_client.chat_completion_json(
        RESUME_SYSTEM_PROMPT,
        user_prompt,
        fallback,
    )