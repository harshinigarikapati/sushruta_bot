"""Load and save children in a local JSON file."""

import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
DB_PATH = DATA_DIR / "children.json"


def _empty_db():
    return {"children": []}


def load_db():
    DATA_DIR.mkdir(exist_ok=True)
    if not DB_PATH.exists():
        save_db(_empty_db())
    with DB_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_db(db):
    DATA_DIR.mkdir(exist_ok=True)
    with DB_PATH.open("w", encoding="utf-8") as f:
        json.dump(db, f, indent=2, ensure_ascii=False)


def list_children():
    return load_db().get("children", [])


def get_child(child_id):
    for child in list_children():
        if child["id"] == child_id:
            return child
    return None


def add_child(name, age, allergies=""):
    db = load_db()
    next_id = str(len(db["children"]) + 1)
    child = {
        "id": next_id,
        "name": name.strip(),
        "age": int(age),
        "allergies": allergies.strip(),
        "visit_notes": "",
        "chat": [],
    }
    db["children"].append(child)
    save_db(db)
    return child


def update_child(child_id, name=None, age=None, allergies=None, visit_notes=None):
    db = load_db()
    for child in db["children"]:
        if child["id"] == child_id:
            if name is not None:
                child["name"] = name.strip()
            if age is not None:
                child["age"] = int(age)
            if allergies is not None:
                child["allergies"] = allergies.strip()
            if visit_notes is not None:
                child["visit_notes"] = visit_notes.strip()
            save_db(db)
            return child
    return None


def append_chat(child_id, role, text):
    db = load_db()
    for child in db["children"]:
        if child["id"] == child_id:
            child.setdefault("chat", []).append({"role": role, "text": text})
            save_db(db)
            return child
    return None


def clear_chat(child_id):
    db = load_db()
    for child in db["children"]:
        if child["id"] == child_id:
            child["chat"] = []
            save_db(db)
            return child
    return None
