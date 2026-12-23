import os
from google import genai

SYSTEM = """You draft job/graduate application materials using ONLY facts explicitly present in the supplied profile and opportunity.
Never invent employers, degrees, dates, grades, skills, awards, publications, language levels, eligibility, or achievements.
If information is missing, use [NEEDS USER INPUT]. Distinguish suggestions from facts. Return concise, editable drafts.
Do not submit applications, access accounts, or claim that anything was sent."""

def draft(profile_text: str, opportunity: dict, kind="cover_letter") -> str:
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("GEMINI_API_KEY is not configured")
    client = genai.Client(api_key=key)
    prompt = f"{SYSTEM}\n\nDocument type: {kind}\nPROFILE FACTS:\n{profile_text}\n\nOPPORTUNITY:\n{opportunity}"
    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-2.0-flash"),
        contents=prompt,
        config={"temperature": 0.2},
    )
    return response.text or ""
