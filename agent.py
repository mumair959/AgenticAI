import ollama
from tools import summarize, extract_skills, bullet_points


def call_llm(prompt):
    response = ollama.chat(
        model="llama3.2:1b",
        messages=[
            {"role": "system", "content": "You are a strict AI agent."},
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]


def decide_tool(user_input):
    prompt = f"""
You are an AI agent.

Available tools:
- summarize
- extract_skills
- bullet_points

RULE:
Respond ONLY with one word:
summarize OR extract_skills OR bullet_points

Input: {user_input}
"""

    decision = call_llm(prompt).strip().lower()
    return decision


def run_agent(user_input):
    tool = decide_tool(user_input)

    if "summarize" in tool:
        return summarize(user_input)

    elif "extract" in tool or "skill" in tool:
        return extract_skills(user_input)

    elif "bullet" in tool:
        return bullet_points(user_input)

    else:
        return {"error": "Could not determine tool", "llm_output": tool}