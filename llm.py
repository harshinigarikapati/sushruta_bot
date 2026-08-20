"""Groq LLM replies. Safety rules: general tips and red flags only."""

import os

from dotenv import load_dotenv
from groq import Groq

from knowledge import DISCLAIMER

load_dotenv()

DEFAULT_MODEL = "llama-3.1-8b-instant"


def get_api_key():
    return (os.getenv("GROQ_API_KEY") or os.getenv("groq_api_key") or "").strip()


def groq_ready():
    return bool(get_api_key())


def _system_prompt(child, mode):
    name = child.get("name") or "the child"
    age = child.get("age")
    allergies = (child.get("allergies") or "none noted").strip()
    visit_notes = (child.get("visit_notes") or "none").strip()
    voice = (
        "Speak in short, kind sentences a young child can follow. Always tell them to get a grown-up."
        if mode == "child"
        else "Speak clearly to a parent. Stay calm and practical."
    )
    return f"""You are Sushruta Bot, a college-project helper for children aged 3 to 13.
{voice}

Child: {name}, age {age}. Allergies: {allergies}. Parent visit notes: {visit_notes}.

Hard rules:
- You are not a doctor. Never diagnose, never name a disease as certain, never give medicine names or doses.
- Only give general home-care ideas and red-flag signs that mean see a doctor or emergency care.
- If the message sounds like an emergency (not breathing, seizure, will not wake, heavy bleeding, severe allergy), say get emergency help now, first.
- If allergies are listed and the question might involve that trigger, warn the parent.
- Keep the answer short (about 8–12 lines). Use two headings: Care tips, See a doctor if.
- End with this line: {DISCLAIMER}
"""


def groq_reply(user_text, child, mode="parent", history=None):
    key = get_api_key()
    if not key:
        raise RuntimeError("Missing Groq API key in .env")

    messages = [{"role": "system", "content": _system_prompt(child, mode)}]
    for msg in (history or [])[-8:]:
        role = "user" if msg.get("role") == "user" else "assistant"
        text = (msg.get("text") or "").strip()
        if text:
            messages.append({"role": role, "content": text})
    messages.append({"role": "user", "content": user_text})

    client = Groq(api_key=key)
    model = os.getenv("GROQ_MODEL", DEFAULT_MODEL)
    result = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.3,
        max_tokens=500,
    )
    text = (result.choices[0].message.content or "").strip()
    if DISCLAIMER not in text:
        text = f"{text}\n\n{DISCLAIMER}"
    return text
