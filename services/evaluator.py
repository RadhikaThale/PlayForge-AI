
import re


def evaluate_content(content, interests):

    text = " ".join([
        str(content.get("title", "")),
        str(content.get("description", "")),
        str(content.get("gameplay", "")),
        str(content.get("storyline", "")),
        " ".join(content.get("unique_features", []))
    ]).lower()

    interest_words = set(
        re.findall(r"\b[a-zA-Z]{3,}\b", interests.lower())
    )

    content_words = set(
        re.findall(r"\b[a-zA-Z]{3,}\b", text)
    )

    overlap = interest_words.intersection(content_words)

    relevance = min(
        100,
        round((len(overlap) / max(len(interest_words), 1)) * 100)
    )

    description_length = len(
        str(content.get("description", "")).split()
    )

    creativity = min(
        100,
        30 + len(content.get("unique_features", [])) * 15
        + min(description_length, 100) // 5
    )

    feasibility = 100 if (
        content.get("gameplay")
        and content.get("storyline")
        and content.get("unique_features")
    ) else 40

    completeness_fields = [
        "title",
        "genre",
        "description",
        "gameplay",
        "target_audience",
        "unique_features",
        "storyline",
        "difficulty"
    ]

    completed = sum(
        1 for field in completeness_fields
        if content.get(field)
    )

    completeness = round(
        completed / len(completeness_fields) * 100
    )

    overall = round(
        relevance * 0.35
        + creativity * 0.25
        + feasibility * 0.20
        + completeness * 0.20
    )

    return {
        "Relevance": relevance,
        "Creativity": creativity,
        "Feasibility": feasibility,
        "Completeness": completeness,
        "Overall": overall
    }
