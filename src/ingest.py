import json


def load_candidates(path):

    candidates = []

    with open(path, "r", encoding="utf-8") as f:

        for line in f:

            line = line.strip()

            if line:
                candidates.append(
                    json.loads(line)
                )

    return candidates


def build_candidate_text(candidate):

    profile = candidate.get("profile", {})

    headline = profile.get(
        "headline",
        ""
    )

    summary = profile.get(
        "summary",
        ""
    )

    skills = " ".join(
        skill.get("name", "")
        for skill in candidate.get(
            "skills",
            []
        )
    )

    experience = " ".join(
        role.get("description", "")
        for role in candidate.get(
            "career_history",
            []
        )
    )

    return f"""
    {headline}
    {summary}
    Skills: {skills}
    Experience: {experience}
    """