"""JSON database persistence and application history service (COS-SRC-004)."""

from datetime import datetime, timezone
import json
from pathlib import Path


DEFAULT_DB_PATH = Path(__file__).resolve().parents[1] / "data" / "db.json"
VALID_STATUSES = ("Applied", "Interview", "Rejected")


def load_db(db_path: Path = DEFAULT_DB_PATH) -> dict:
    """Load the JSON database from disk."""
    with open(db_path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def save_db(data: dict, db_path: Path = DEFAULT_DB_PATH) -> None:
    """Write the JSON database back to disk."""
    with open(db_path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2)


def authenticate_user(
    email: str, password: str, db_path: Path = DEFAULT_DB_PATH
) -> dict | None:
    """Validate demo user credentials against db.json."""
    db = load_db(db_path)
    for user in db.get("users", []):
        if user.get("email") == email and user.get("password") == password:
            return {
                "id": user["id"],
                "name": user["name"],
                "email": user["email"],
            }
    return None


def get_profile(user_id: str, db_path: Path = DEFAULT_DB_PATH) -> dict | None:
    """Return the stored career profile for a user."""
    db = load_db(db_path)
    return db.get("profiles", {}).get(user_id)


def list_applications(
    user_id: str | None = None, db_path: Path = DEFAULT_DB_PATH
) -> list[dict]:
    """Return saved applications, optionally filtered by user_id."""
    db = load_db(db_path)
    apps = db.get("applications", [])
    if user_id is None:
        return apps
    return [app for app in apps if app.get("user_id") == user_id]


def save_application(
    user_id: str,
    job_title: str,
    company: str,
    matched_skills: list[str],
    tailored_resume: str,
    status: str = "Applied",
    db_path: Path = DEFAULT_DB_PATH,
) -> dict:
    """Append a saved application to db.json and return the new record."""
    if status not in VALID_STATUSES:
        raise ValueError(f"Invalid status: {status}")

    db = load_db(db_path)
    applications = db.setdefault("applications", [])
    new_record = {
        "id": f"app-{len(applications) + 1:03d}",
        "user_id": user_id,
        "job_title": job_title,
        "company": company,
        "status": status,
        "saved_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "matched_skills": matched_skills,
        "tailored_resume": tailored_resume,
    }
    applications.append(new_record)
    save_db(db, db_path)
    return new_record


def update_application_status(
    app_id: str,
    status: str,
    db_path: Path = DEFAULT_DB_PATH,
) -> dict | None:
    """Update the status of a saved application in db.json."""
    if status not in VALID_STATUSES:
        raise ValueError(f"Invalid status: {status}")

    db = load_db(db_path)
    for app in db.get("applications", []):
        if app.get("id") == app_id:
            app["status"] = status
            save_db(db, db_path)
            return app
    return None
