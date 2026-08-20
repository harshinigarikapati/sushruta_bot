"""Sushruta Bot — Streamlit UI. Local JSON only, no separate backend."""

import streamlit as st

import data
from bot import reply
from knowledge import CHAT_TOPICS, DISCLAIMER, LEARN_TOPICS, SAMPLE_VISIT_NOTES
from llm import groq_ready

st.set_page_config(page_title="Sushruta Bot", page_icon="🩺", layout="centered")


def init_state():
    if "child_id" not in st.session_state:
        kids = data.list_children()
        st.session_state.child_id = kids[0]["id"] if kids else None
    if "mode" not in st.session_state:
        st.session_state.mode = "parent"


def current_child():
    cid = st.session_state.get("child_id")
    if not cid:
        return None
    return data.get_child(cid)


def send_message(text, topic=None):
    child = current_child()
    if not child:
        st.warning("Add a child profile first.")
        return
    text = (text or "").strip()
    if not text and not topic:
        return
    shown = text or next(t["label"] for t in CHAT_TOPICS if t["id"] == topic)
    history = child.get("chat") or []
    answer = reply(
        shown,
        child,
        mode=st.session_state.mode,
        topic=topic,
        history=history,
    )
    data.append_chat(child["id"], "user", shown)
    data.append_chat(child["id"], "bot", answer)


def sidebar():
    st.sidebar.title("Sushruta Bot")
    st.sidebar.caption("For children 3–13 · local file + Groq")
    if groq_ready():
        st.sidebar.success("Groq LLM: on")
    else:
        st.sidebar.warning("Groq LLM: off — add groq_api_key in .env")

    st.session_state.mode = st.sidebar.radio(
        "Who is using the app?",
        ["parent", "child"],
        format_func=lambda m: "Parent" if m == "parent" else "Child",
        horizontal=True,
    )

    kids = data.list_children()
    if kids:
        labels = {c["id"]: f"{c['name']} ({c['age']} yrs)" for c in kids}
        st.session_state.child_id = st.sidebar.selectbox(
            "Child profile",
            options=list(labels.keys()),
            index=list(labels.keys()).index(st.session_state.child_id)
            if st.session_state.child_id in labels
            else 0,
            format_func=lambda i: labels[i],
        )
        child = current_child()
        if child and child.get("allergies"):
            st.sidebar.info(f"Allergies: {child['allergies']}")
    else:
        st.sidebar.warning("No child yet. Add one below.")

    with st.sidebar.expander("Add child", expanded=not kids):
        with st.form("add_child"):
            name = st.text_input("Name")
            age = st.number_input("Age", min_value=3, max_value=13, value=7)
            allergies = st.text_input("Allergies (or None)")
            if st.form_submit_button("Save child"):
                if not name.strip():
                    st.error("Name is required.")
                else:
                    child = data.add_child(name, age, allergies)
                    st.session_state.child_id = child["id"]
                    st.success(f"Saved {child['name']}.")
                    st.rerun()


def page_chat():
    child = current_child()
    if not child:
        st.info("Add a child in the sidebar to start chatting.")
        return

    if st.session_state.mode == "child":
        st.subheader(f"Hi {child['name']} 👋")
        st.write("Tap a button or type a short word. A grown-up should sit with you.")
    else:
        st.subheader(f"Chat for {child['name']}")
        st.write("Use topic buttons or type a short question. Tips only — not a diagnosis.")

    cols = st.columns(3)
    for i, topic in enumerate(CHAT_TOPICS):
        if cols[i % 3].button(topic["label"], use_container_width=True):
            send_message(topic["label"], topic=topic["id"])
            st.rerun()

    for msg in child.get("chat", []):
        with st.chat_message("user" if msg["role"] == "user" else "assistant"):
            st.markdown(msg["text"])

    prompt = st.chat_input("Type here… e.g. cough, fever, tummy")
    if prompt:
        send_message(prompt)
        st.rerun()

    if child.get("chat") and st.button("Clear this chat"):
        data.clear_chat(child["id"])
        st.rerun()


def page_learn():
    if st.session_state.mode == "child":
        st.subheader("Let's learn")
        st.write("Short, simple healthy habits.")
    else:
        st.subheader("Health education")
        st.write("Share these with your child. They are general habits, not treatment.")

    for topic in LEARN_TOPICS:
        with st.expander(topic["title"], expanded=False):
            for point in topic["points"]:
                st.markdown(f"- {point}")


def page_profile():
    child = current_child()
    if not child:
        st.info("Add a child in the sidebar first.")
        return

    st.subheader("Child record")
    st.caption("Stored in data/children.json on this computer.")

    with st.form("edit_child"):
        name = st.text_input("Name", value=child["name"])
        age = st.number_input("Age", min_value=3, max_value=13, value=int(child["age"]))
        allergies = st.text_input("Allergies", value=child.get("allergies") or "")
        visit_notes = st.text_area(
            "When to visit a doctor (notes)",
            value=child.get("visit_notes") or "",
            height=120,
        )
        st.caption("Example notes you can copy:")
        st.write(" · ".join(SAMPLE_VISIT_NOTES))
        if st.form_submit_button("Update record"):
            data.update_child(
                child["id"],
                name=name,
                age=age,
                allergies=allergies,
                visit_notes=visit_notes,
            )
            st.success("Record saved.")
            st.rerun()


def main():
    init_state()
    sidebar()
    st.title("Sushruta Bot")
    st.warning(DISCLAIMER)

    chat_tab, learn_tab, profile_tab = st.tabs(["Chat", "Learn", "Profile"])
    with chat_tab:
        page_chat()
    with learn_tab:
        page_learn()
    with profile_tab:
        page_profile()


if __name__ == "__main__":
    main()
