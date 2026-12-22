from typing import Any


def _normalize(value: str | None) -> str:
    return (value or "").strip().lower()


def get_course_skills_map() -> dict[str, list[str]]:
    """
    Course slug -> skills / tags
    """
    return {
        "c-basics": ["c", "programming", "logic"],
        "cpp-basics": ["c++", "oops", "stl", "programming"],
        "python-basics": ["python", "programming", "scripting"],
        "html-css": ["html", "css", "frontend", "web"],
        "javascript-basics": ["javascript", "frontend", "web", "dom"],
        "react-basics": ["react", "frontend", "web", "components"],
        "sql-basics": ["sql", "database", "queries"],
        "dbms": ["dbms", "database", "sql"],
        "oops": ["oops", "c++", "java", "design"],
        "operating-systems": ["os", "process", "memory", "scheduling"],
        "computer-networks": ["cn", "networking", "http", "tcp/ip"],
        "dsa-arrays": ["dsa", "arrays", "problem solving"],
        "dsa-linked-lists": ["dsa", "linked list", "problem solving"],
        "aptitude-basics": ["aptitude", "quant", "reasoning"],
        "resume-building": ["resume", "ats", "projects"],
        "interview-prep": ["interview", "hr", "communication", "behavioral"],
    }


def recommend_course_slugs(
    target_role: str | None,
    target_company: str | None,
) -> list[dict[str, Any]]:
    """
    Returns ordered course recommendations:
    [
      {
        "slug": "dsa-arrays",
        "priority_score": 95,
        "ai_reason": "...",
      }
    ]
    """
    role = _normalize(target_role)
    company = _normalize(target_company)

    recommendations: list[dict[str, Any]] = []

    def add(slug: str, score: int, reason: str) -> None:
        recommendations.append(
            {
                "slug": slug,
                "priority_score": score,
                "ai_reason": reason,
            }
        )

    # ---------- SOFTWARE / SDE ----------
    if any(k in role for k in ["sde", "software", "developer", "backend", "full stack", "fullstack"]):
        add("dsa-arrays", 98, "Recommended because software roles heavily test DSA and problem solving.")
        add("dsa-linked-lists", 95, "Linked list and pointer questions are common in coding rounds.")
        add("oops", 92, "OOP concepts are frequently asked in placement and software interviews.")
        add("dbms", 90, "DBMS is important for interviews, projects, and backend roles.")
        add("operating-systems", 88, "OS concepts are commonly asked in technical interviews.")
        add("computer-networks", 84, "Networking basics help in interviews and system understanding.")
        add("sql-basics", 82, "SQL is useful for backend, projects, and database questions.")
        add("interview-prep", 78, "Mock interview prep helps convert technical knowledge into better answers.")
        add("resume-building", 72, "A stronger resume improves shortlist chances for software roles.")

    # ---------- FRONTEND ----------
    if any(k in role for k in ["frontend", "front end", "react", "web"]):
        add("html-css", 96, "Frontend roles need strong HTML/CSS fundamentals.")
        add("javascript-basics", 95, "JavaScript is core for frontend interviews and projects.")
        add("react-basics", 93, "React is highly relevant for frontend internships and jobs.")
        add("interview-prep", 75, "Frontend interviews also need project explanation and communication.")
        add("resume-building", 70, "A frontend-focused resume with projects helps in shortlisting.")

    # ---------- DATA / ANALYTICS ----------
    if any(k in role for k in ["data", "analyst", "analytics"]):
        add("python-basics", 95, "Python is commonly used in data and analytics roles.")
        add("sql-basics", 94, "SQL is one of the most important skills for data roles.")
        add("aptitude-basics", 80, "Aptitude rounds are common in analytics and service-company hiring.")
        add("interview-prep", 70, "Interview prep helps explain projects and analytical thinking clearly.")

    # ---------- DEFAULT / UNKNOWN ROLE ----------
    if not recommendations:
        add("dsa-arrays", 90, "Core DSA is useful for most placement coding rounds.")
        add("oops", 85, "OOP concepts are common across software interviews.")
        add("dbms", 82, "DBMS is one of the most asked interview subjects.")
        add("aptitude-basics", 78, "Aptitude is important in many placement tests.")
        add("resume-building", 72, "A strong resume is needed regardless of role.")
        add("interview-prep", 70, "Interview preparation helps in HR and technical rounds.")

    # ---------- COMPANY BOOSTS ----------
    if any(k in company for k in ["google", "amazon", "microsoft", "adobe", "atlassian", "uber"]):
        recommendations.append({
            "slug": "dsa-arrays",
            "priority_score": 100,
            "ai_reason": "Top product companies strongly emphasize DSA and coding interviews.",
        })
        recommendations.append({
            "slug": "dsa-linked-lists",
            "priority_score": 97,
            "ai_reason": "Linked list, recursion, and problem-solving questions are common in top tech interviews.",
        })

    if any(k in company for k in ["tcs", "infosys", "wipro", "cognizant", "capgemini", "accenture"]):
        recommendations.append({
            "slug": "aptitude-basics",
            "priority_score": 95,
            "ai_reason": "Service-company hiring often includes aptitude and reasoning rounds.",
        })
        recommendations.append({
            "slug": "interview-prep",
            "priority_score": 84,
            "ai_reason": "HR + communication rounds are important in service-company placements.",
        })

    # deduplicate by slug, keep highest score
    best_by_slug: dict[str, dict[str, Any]] = {}
    for item in recommendations:
        slug = item["slug"]
        if slug not in best_by_slug or item["priority_score"] > best_by_slug[slug]["priority_score"]:
            best_by_slug[slug] = item

    final_recommendations = sorted(
        best_by_slug.values(),
        key=lambda x: x["priority_score"],
        reverse=True,
    )

    return final_recommendations