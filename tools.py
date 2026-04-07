def summarize(text: str):
    return f"Summary: {text[:120]}..."


def extract_skills(text: str):
    skills = []
    keywords = ["python", "laravel", "react", "vue", "angular", "sql", "api"]

    for word in keywords:
        if word.lower() in text.lower():
            skills.append(word)

    return {"skills": skills}


def bullet_points(text: str):
    sentences = text.split(".")
    return [s.strip() for s in sentences if s.strip()]