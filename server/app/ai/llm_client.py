import json
from typing import Any, Optional

import httpx

from app.core.config import get_settings
from app.utils.helpers import safe_json_loads
from app.utils.logger import logger

settings = get_settings()


class LLMClient:
    """OpenAI-compatible LLM client wrapper."""

    def __init__(self) -> None:
        self.api_key = settings.openai_api_key
        self.base_url = settings.openai_base_url.rstrip("/")
        self.model = settings.openai_model

    @property
    def is_configured(self) -> bool:
        return bool(self.api_key and self.api_key != "your-api-key-here")

    async def chat_completion(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.4,
        json_mode: bool = True,
    ) -> str:
        if not self.is_configured:
            logger.warning("OPENAI_API_KEY not configured — using mock response")
            return self._mock_response(user_prompt)

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": temperature,
        }
        if json_mode:
            payload["response_format"] = {"type": "json_object"}

        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload,
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]

    async def chat_completion_json(
        self,
        system_prompt: str,
        user_prompt: str,
        fallback: dict[str, Any],
    ) -> dict[str, Any]:
        raw = await self.chat_completion(system_prompt, user_prompt)
        parsed = safe_json_loads(raw, default=None)
        if isinstance(parsed, dict):
            return parsed
        logger.warning("LLM returned non-JSON; using fallback")
        return fallback

    def _mock_response(self, user_prompt: str) -> str:
        """Deterministic mock for local dev without API key."""
        if "resume" in user_prompt.lower() or "cv" in user_prompt.lower():
            return json.dumps({
                "score": 72,
                "strengths": ["Clear project descriptions", "Relevant tech stack"],
                "weaknesses": ["Missing quantified impact", "Weak summary section"],
                "missing_skills": ["System design basics", "Docker/Kubernetes"],
                "ats_issues": ["Use standard section headings", "Avoid tables and graphics"],
                "project_feedback": ["Add metrics to project outcomes", "Highlight your role clearly"],
                "summary": "Solid foundation for campus placements; improve ATS formatting and add measurable results.",
            })
        if "interview question" in user_prompt.lower() or "generate questions" in user_prompt.lower():
            return json.dumps({
                "questions": [
                    "Tell me about yourself and why you want this role.",
                    "Explain a challenging project you worked on recently.",
                    "How would you optimize search in a sorted array?",
                    "Describe a time you handled conflict in a team.",
                    "What are your strengths and areas for improvement?",
                ]
            })
        if "evaluate" in user_prompt.lower() or "feedback" in user_prompt.lower():
            return json.dumps({
                "score": 75,
                "feedback": "Good structure and relevant examples. Add more technical depth and quantify impact.",
                "clarity": 4,
                "correctness": 3,
                "confidence": 4,
                "technical_depth": 3,
                "communication": 4,
            })
        if "study plan" in user_prompt.lower():
            return json.dumps({
                "weeks": [
                    {
                        "week": 1,
                        "focus": "Aptitude fundamentals + arrays",
                        "tasks": [
                            "Solve 20 aptitude questions daily",
                            "Study arrays and two pointers",
                            "Revise resume intro and elevator pitch",
                        ],
                        "coding_goals": ["Solve 15 easy array problems"],
                        "aptitude_goals": ["Percentages, ratios, time-speed-distance"],
                        "interview_goals": ["Prepare 2-min self introduction"],
                    },
                    {
                        "week": 2,
                        "focus": "Linked lists + HR prep",
                        "tasks": [
                            "Study linked list patterns",
                            "Mock HR questions practice",
                            "Review company-specific values",
                        ],
                        "coding_goals": ["Reverse linked list, detect cycle"],
                        "aptitude_goals": ["Probability and permutations"],
                        "interview_goals": ["STAR method for behavioral answers"],
                    },
                ],
                "summary": "Balanced plan covering DSA, aptitude, and interview readiness.",
            })
        return json.dumps({"message": "Mock LLM response"})


llm_client = LLMClient()
