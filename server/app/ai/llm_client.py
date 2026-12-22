import json
from typing import Any

from openai import OpenAI

from app.core.config import get_settings
from app.utils.helpers import safe_json_loads
from app.utils.logger import logger

settings = get_settings()


class LLMClient:
    """LLM client for NVIDIA / OpenAI-compatible APIs."""

    def __init__(self) -> None:
        self.api_key = settings.ai_api_key
        self.base_url = settings.ai_base_url.rstrip("/")
        self.model = settings.ai_model

        self.client = None
        if self.api_key:
            self.client = OpenAI(
                api_key=self.api_key,
                base_url=self.base_url,
            )

    @property
    def is_configured(self) -> bool:
        return bool(self.api_key and self.client is not None)

    async def chat_completion(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.4,
        json_mode: bool = True,
    ) -> str:
        if not self.is_configured:
            logger.warning("AI_API_KEY not configured — using mock response")
            return self._mock_response(user_prompt)

        try:
            final_user_prompt = user_prompt
            if json_mode:
                final_user_prompt += "\n\nReturn ONLY valid JSON. No markdown. No code fences."

            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": final_user_prompt},
                ],
                temperature=temperature,
                top_p=0.95,
                max_tokens=4096,
                extra_body={
                    "chat_template_kwargs": {
                        "thinking": False
                    }
                },
                stream=False,
            )

            content = completion.choices[0].message.content
            if content:
                return content

            logger.warning("LLM returned empty response; using mock response")
            return self._mock_response(user_prompt)

        except Exception as exc:
            logger.exception("LLM API call failed: %s", exc)
            return self._mock_response(user_prompt)

    async def chat_completion_json(
        self,
        system_prompt: str,
        user_prompt: str,
        fallback: dict[str, Any],
    ) -> dict[str, Any]:
        raw = await self.chat_completion(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            json_mode=True,
        )

        cleaned = raw.strip()

        # Remove markdown code fences if model returns them
        if cleaned.startswith("```"):
            cleaned = cleaned.replace("```json", "").replace("```", "").strip()

        parsed = safe_json_loads(cleaned, default=None)
        if isinstance(parsed, dict):
            return parsed

        logger.warning("LLM returned non-JSON; using fallback")
        return fallback

    def _mock_response(self, user_prompt: str) -> str:
        lower = user_prompt.lower()

        if "resume" in lower or "cv" in lower:
            return json.dumps({
                "score": 72,
                "strengths": ["Clear project descriptions", "Relevant tech stack"],
                "weaknesses": ["Missing quantified impact", "Weak summary section"],
                "missing_skills": ["System design basics", "Docker/Kubernetes"],
                "ats_issues": ["Use standard section headings", "Avoid tables and graphics"],
                "project_feedback": ["Add metrics to project outcomes", "Highlight your role clearly"],
                "summary": "Solid foundation for campus placements; improve ATS formatting and add measurable results."
            })

        if "interview question" in lower or "generate questions" in lower:
            return json.dumps({
                "questions": [
                    "Tell me about yourself and why you want this role.",
                    "Explain a challenging project you worked on recently.",
                    "How would you optimize search in a sorted array?",
                    "Describe a time you handled conflict in a team.",
                    "What are your strengths and areas for improvement?"
                ]
            })

        if "evaluate" in lower or "feedback" in lower:
            return json.dumps({
                "score": 75,
                "feedback": "Good structure and relevant examples. Add more technical depth and quantify impact.",
                "clarity": 4,
                "correctness": 3,
                "confidence": 4,
                "technical_depth": 3,
                "communication": 4
            })

        if "study plan" in lower:
            return json.dumps({
                "weeks": [
                    {
                        "week": 1,
                        "focus": "Aptitude fundamentals + arrays",
                        "tasks": [
                            "Solve 20 aptitude questions daily",
                            "Study arrays and two pointers",
                            "Revise resume intro and elevator pitch"
                        ],
                        "coding_goals": ["Solve 15 easy array problems"],
                        "aptitude_goals": ["Percentages, ratios, time-speed-distance"],
                        "interview_goals": ["Prepare 2-min self introduction"]
                    }
                ],
                "summary": "Balanced plan covering DSA, aptitude, and interview readiness."
            })

        return json.dumps({"message": "Mock LLM response"})


llm_client = LLMClient()