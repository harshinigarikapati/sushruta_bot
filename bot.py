"""Chat replies: Groq LLM first, local keyword tips as backup."""

from knowledge import KEYWORD_MAP, REPLIES, DISCLAIMER
from llm import groq_ready, groq_reply


def detect_topic(text):
    lowered = (text or "").lower()
    for topic, words in KEYWORD_MAP.items():
        for word in words:
            if word in lowered:
                return topic
    return None


def format_reply(topic, child, mode="parent"):
    info = REPLIES[topic]
    name = child.get("name") or "the child"
    age = child.get("age")
    allergies = (child.get("allergies") or "").strip()

    if mode == "child":
        lines = [f"Hi {name}! Here are gentle care tips. A grown-up should help."]
    else:
        lines = [f"General care ideas for {name} (age {age}). This is not a diagnosis."]

    lines.append("")
    lines.append("Care tips:")
    for tip in info["tips"]:
        lines.append(f"- {tip}")

    lines.append("")
    lines.append("See a doctor / urgent help if:")
    for flag in info["red_flags"]:
        lines.append(f"- {flag}")

    if allergies:
        lines.append("")
        lines.append(f"Saved allergy note: {allergies}")
        lines.append("If this visit might involve that trigger, stop and get medical help.")

    lines.append("")
    lines.append(DISCLAIMER)
    return "\n".join(lines)


def local_reply(user_text, child, mode="parent", topic=None):
    topic = topic or detect_topic(user_text)
    if not topic:
        if mode == "child":
            return (
                "I did not quite get that. You can tap a button "
                "(Fever, Cough, Tummy…) or type a short word like “cough”.\n\n"
                "If someone cannot breathe, has a seizure, or will not wake up, "
                "a grown-up must get emergency help now.\n\n" + DISCLAIMER
            )
        return (
            "Try a topic button or a short phrase (fever, cough, tummy, cut, headache, tired).\n\n"
            "For emergency signs (not breathing well, seizure, unconscious), "
            "call emergency services.\n\n" + DISCLAIMER
        )
    return format_reply(topic, child, mode=mode)


def reply(user_text, child, mode="parent", topic=None, history=None):
    if groq_ready():
        try:
            return groq_reply(user_text, child, mode=mode, history=history)
        except Exception:
            extra = "\n\n(Groq was unavailable, so this is a local backup reply.)"
            return local_reply(user_text, child, mode=mode, topic=topic) + extra
    return local_reply(user_text, child, mode=mode, topic=topic)
