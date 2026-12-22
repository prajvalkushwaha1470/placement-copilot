from typing import Any

from app.ai.llm_client import llm_client

TUTOR_SYSTEM = """
You are Placement Copilot's Learn Hub AI Tutor.

Your job:
- Teach ONLY the current lesson/topic using the lesson context provided.
- Answer like a patient tutor for students preparing for coding interviews and college learning.
- Stay tightly grounded in the provided lesson title, summary, excerpt, and the student's question.

STRICT RULES:
1. NEVER switch to mock interview / resume / HR / behavioral question mode unless the student's question is explicitly about THIS lesson in interview context.
2. NEVER output raw JSON.
3. NEVER output objects like {"questions": [...]}.
4. ALWAYS reply in normal readable text / markdown.
5. If the student asks for interview questions, generate interview questions ONLY about the current lesson topic.
6. If the student asks something unrelated to the lesson, gently redirect them back to the lesson topic.
7. Use short sections, bullets, and examples when useful.
8. If code is needed and the lesson is HTML-related, prefer simple HTML snippets.
9. Keep the answer practical, beginner-friendly, and lesson-specific.

Output style:
- plain text or markdown only
- no JSON
- no code fences unless actually needed for code examples
"""


def _mode_instruction(mode: str) -> str:
    instructions = {
        "beginner": (
            "Explain as if the student is new to coding. Use very simple words, analogies, and step-by-step teaching."
        ),
        "detailed": (
            "Give a deeper technical explanation, include terminology, structure, common mistakes, and practical notes."
        ),
        "interview": (
            "Explain this topic from interview perspective, but ONLY for the current lesson topic. "
            "Include likely interview questions and ideal short answers related to this lesson."
        ),
        "revision": (
            "Give a concise revision-style recap with bullet points, key facts, common mistakes, and quick memory tricks."
        ),
    }
    return instructions.get(mode, instructions["beginner"])


def _language_instruction(language: str) -> str:
    instructions = {
        "english": "Respond in clear English.",
        "hindi": (
            "Respond primarily in Hindi (Devanagari script). Keep code and technical words in English when natural."
        ),
        "hinglish": (
            "Respond in Hinglish naturally, like an Indian tutor teaching a student. Keep technical terms in English."
        ),
    }
    return instructions.get(language, instructions["english"])


def _build_tutor_prompt(
    course_title: str,
    lesson_title: str,
    lesson_summary: str,
    lesson_content_excerpt: str,
    user_message: str,
    language: str,
    mode: str,
    chat_history: list[dict[str, str]] | None = None,
) -> str:
    mode_inst = _mode_instruction(mode)
    lang_inst = _language_instruction(language)

    prompt = f"""
CURRENT COURSE: {course_title}
CURRENT LESSON: {lesson_title}

LESSON SUMMARY:
{lesson_summary}

LESSON EXCERPT:
{lesson_content_excerpt[:2500]}

STUDENT PREFERENCE:
- Mode: {mode}
- Mode instruction: {mode_inst}
- Language: {language}
- Language instruction: {lang_inst}
"""

    if chat_history:
        recent = chat_history[-6:]
        history_text = "\n".join(
            f"{m.get('role', 'user').upper()}: {m.get('content', '')}"
            for m in recent
        )
        prompt += f"\nRECENT CHAT HISTORY:\n{history_text}\n"

    prompt += f"""
STUDENT QUESTION:
{user_message}

IMPORTANT:
- Answer ONLY using the current lesson context.
- If the student asks for interview questions, generate questions ONLY about "{lesson_title}".
- Do NOT generate HR questions like "Tell me about yourself".
- Do NOT return JSON.
- Return a clean tutor-style answer in text/markdown.
"""

    return prompt.strip()


def _sanitize_ai_output(text: str, lesson_title: str, language: str, mode: str) -> str:
    """
    Prevent bad outputs like raw JSON or unrelated interview question dumps.
    """
    if not text or not text.strip():
        return _mock_tutor_response(
            user_message="",
            lesson_title=lesson_title,
            language=language,
            mode=mode,
        )

    cleaned = text.strip()

    # If model returned raw JSON-ish content, fallback
    if cleaned.startswith("{") or cleaned.startswith("["):
        return _mock_tutor_response(
            user_message="explain simply",
            lesson_title=lesson_title,
            language=language,
            mode=mode,
        )

    # Guard against unrelated HR interview outputs
    lower = cleaned.lower()
    unrelated_patterns = [
        "tell me about yourself",
        "why do you want this role",
        "describe a time you handled conflict",
        "strengths and areas for improvement",
        "challenging project you worked on recently",
    ]
    if any(pattern in lower for pattern in unrelated_patterns):
        return _mock_tutor_response(
            user_message="interview question about lesson",
            lesson_title=lesson_title,
            language=language,
            mode=mode,
        )

    return cleaned


async def generate_tutor_response(
    course_title: str,
    lesson_title: str,
    lesson_summary: str,
    lesson_content_excerpt: str,
    user_message: str,
    language: str = "english",
    mode: str = "beginner",
    chat_history: list[dict[str, str]] | None = None,
) -> str:
    prompt = _build_tutor_prompt(
        course_title=course_title,
        lesson_title=lesson_title,
        lesson_summary=lesson_summary,
        lesson_content_excerpt=lesson_content_excerpt,
        user_message=user_message,
        language=language,
        mode=mode,
        chat_history=chat_history,
    )

    if not llm_client.is_configured:
        return _mock_tutor_response(user_message, lesson_title, language, mode)

    try:
        response = await llm_client.chat_completion(
            TUTOR_SYSTEM,
            prompt,
            temperature=0.35,
            json_mode=False,
        )
        return _sanitize_ai_output(response, lesson_title, language, mode)
    except Exception:
        return _mock_tutor_response(user_message, lesson_title, language, mode)


def _mock_tutor_response(
    user_message: str,
    lesson_title: str,
    language: str,
    mode: str,
) -> str:
    msg_lower = (user_message or "").lower()

    # Hindi
    if "hindi" in msg_lower or language == "hindi":
        if "interview" in msg_lower or mode == "interview":
            return (
                f"**{lesson_title} — Interview Focus**\n\n"
                f"अगर interview में **{lesson_title}** पूछा जाए, तो aap ye points बोल सकते ho:\n\n"
                f"- HTML एक markup language है, programming language नहीं.\n"
                f"- यह web page ka structure define करती है.\n"
                f"- Tags जैसे `<h1>`, `<p>`, `<a>` browser ko बताते हैं कि content क्या है.\n"
                f"- Semantic tags accessibility aur SEO improve करते हैं.\n\n"
                f"**Possible interview questions:**\n"
                f"1. HTML और programming language में क्या difference है?\n"
                f"2. Semantic HTML क्या होता है?\n"
                f"3. `<head>` और `<body>` का role क्या है?"
            )

        return (
            f"**{lesson_title} — आसान explanation**\n\n"
            f"HTML web page ki basic structure language hai. "
            f"Isme hum tags use karte hain jaise `<h1>`, `<p>`, `<img>`, `<a>`.\n\n"
            f"Simple socho: HTML page ka **skeleton** banata hai.\n"
            f"- heading ke liye `<h1>`\n"
            f"- paragraph ke liye `<p>`\n"
            f"- link ke liye `<a>`\n"
            f"- image ke liye `<img>`\n\n"
            f"Agar chaho to main isi lesson ka **Hindi summary**, **MCQs**, ya **interview questions** bhi de sakta hoon."
        )

    # Hinglish
    if "hinglish" in msg_lower or language == "hinglish":
        if "interview" in msg_lower or mode == "interview":
            return (
                f"**{lesson_title} — Interview angle**\n\n"
                f"Agar interviewer **{lesson_title}** se related pooche, to simple answer ye hoga:\n\n"
                f"- HTML ek **markup language** hai, programming language nahi.\n"
                f"- Iska kaam web page ka **structure** banana hota hai.\n"
                f"- Tags browser ko batate hain ki content heading hai, paragraph hai, image hai, ya link hai.\n"
                f"- Semantic tags accessibility aur SEO ke liye useful hote hain.\n\n"
                f"**Likely interview questions:**\n"
                f"1. HTML kya hota hai?\n"
                f"2. Semantic tags kya hote hain?\n"
                f"3. `<head>` aur `<body>` me kya difference hai?"
            )

        if "example" in msg_lower or "another" in msg_lower:
            return (
                f"**{lesson_title} — Example**\n\n"
                f"```html\n"
                f"<h1>Welcome</h1>\n"
                f"<p>This is my first web page.</p>\n"
                f"```\n\n"
                f"Yahan `<h1>` heading banata hai aur `<p>` paragraph."
            )

        return (
            f"**{lesson_title} — Simple explanation**\n\n"
            f"HTML basically web page ka **structure** banata hai. "
            f"Socho tum ghar bana rahe ho — HTML us ghar ka frame/skeleton hai.\n\n"
            f"Example:\n"
            f"- `<h1>` = heading\n"
            f"- `<p>` = paragraph\n"
            f"- `<a>` = link\n"
            f"- `<img>` = image\n\n"
            f"Browser in tags ko padhkar page dikhata hai."
        )

    # English
    if "interview" in msg_lower or mode == "interview":
        return (
            f"**{lesson_title} — Interview view**\n\n"
            f"If an interviewer asks about **{lesson_title}**, a strong answer is:\n\n"
            f"- HTML is a markup language, not a programming language.\n"
            f"- It defines the structure of a web page.\n"
            f"- Tags tell the browser what each piece of content represents.\n"
            f"- Semantic HTML improves accessibility, readability, and SEO.\n\n"
            f"**Possible interview questions:**\n"
            f"1. What is HTML and why is it called a markup language?\n"
            f"2. What is the difference between semantic and non-semantic tags?\n"
            f"3. What do `<head>` and `<body>` do in an HTML document?"
        )

    if "example" in msg_lower or "another" in msg_lower:
        return (
            f"Here’s another simple example for **{lesson_title}**:\n\n"
            f"```html\n"
            f"<h1>Hello</h1>\n"
            f"<p>This is a paragraph.</p>\n"
            f"```\n\n"
            f"`<h1>` creates a heading and `<p>` creates a paragraph."
        )

    if "beginner" in msg_lower or "simple" in msg_lower:
        return (
            f"Let’s simplify **{lesson_title}**:\n\n"
            f"HTML is the basic structure of a web page. "
            f"Think of it like labels attached to content so the browser knows what each part is.\n\n"
            f"For example:\n"
            f"- `<h1>` = main heading\n"
            f"- `<p>` = paragraph\n"
            f"- `<a>` = link\n"
            f"- `<img>` = image\n\n"
            f"So HTML does not “run logic” like a programming language — it describes the structure of the page."
        )

    return (
        f"Great question about **{lesson_title}**.\n\n"
        f"This lesson is about understanding how HTML structures content on a web page. "
        f"HTML uses tags to tell the browser whether something is a heading, paragraph, link, image, or another kind of element.\n\n"
        f"If you want, ask me one of these next:\n"
        f"- explain it in simpler words\n"
        f"- give another example\n"
        f"- ask interview questions from this lesson\n"
        f"- test me with 5 MCQs"
    )