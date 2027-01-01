
import requests
import json
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"


def check_ollama():
    try:
        response = requests.get(
            "http://localhost:11434/api/tags",
            timeout=5
        )
        response.raise_for_status()

        models = [
            item["name"]
            for item in response.json().get("models", [])
        ]

        return any(
            model == MODEL or model.startswith(MODEL + "-")
            for model in models
        )

    except requests.RequestException:
        return False


def generate_content(prompt):

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0.7,
            "num_predict": 1200
        }
    }

    start_time = time.time()

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=600
    )

    response.raise_for_status()

    result = response.json()

    elapsed = round(time.time() - start_time, 2)

    raw_output = result.get("response", "{}")

    try:
        content = json.loads(raw_output)
    except json.JSONDecodeError:
        content = {
            "title": "Generated Game",
            "genre": "Adventure",
            "description": raw_output,
            "gameplay": "Explore and complete challenges.",
            "target_audience": "General players",
            "unique_features": ["Interactive gameplay"],
            "storyline": "An exciting adventure.",
            "difficulty": "Medium"
        }

    return {
        "content": content,
        "latency": elapsed,
        "model": MODEL
    }


def build_prompt(interests, genre, platform, difficulty, audience):

    return f"""
You are an expert game designer and creative content engine.

Create ONE original and detailed game concept.

USER PROFILE:
Interests: {interests}
Preferred genre: {genre}
Platform: {platform}
Difficulty: {difficulty}
Target audience: {audience}

REQUIREMENTS:
1. Make the game concept personalized.
2. Avoid generic ideas.
3. Provide creative gameplay mechanics.
4. Ensure the game is technically feasible.
5. Explain what makes it unique.
6. Return valid JSON only.

JSON FORMAT:
{{
    "title": "Game title",
    "genre": "Game genre",
    "description": "Detailed game description",
    "gameplay": "How the game works",
    "target_audience": "Target audience",
    "unique_features": [
        "Feature 1",
        "Feature 2",
        "Feature 3"
    ],
    "storyline": "Game storyline",
    "difficulty": "Difficulty level"
}}
"""


def build_baseline_prompt(interests, genre, platform, difficulty, audience):

    return f"""
Suggest a game idea.

Interests: {interests}
Genre: {genre}
Platform: {platform}
Difficulty: {difficulty}
Audience: {audience}

Return JSON with these fields:
title, genre, description, gameplay, target_audience,
unique_features, storyline, difficulty.
"""
