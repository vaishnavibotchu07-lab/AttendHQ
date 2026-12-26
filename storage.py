import json
from pathlib import Path

DATA_DIR = Path("data")
EMPLOYEES_FILE = DATA_DIR / "employees.json"
ATTENDANCE_FILE = DATA_DIR / "attendance.json"
PROFILE_FILE = DATA_DIR / "profile.json"

DEFAULT_PROFILE = {
    "name": "Admin",
    "role": "Employer",
    "company": "AttendHQ",
    "email": "",
}


def _read_json(path: Path, default):
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            pass
    return default


def _write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def load_employees() -> list:
    data = _read_json(EMPLOYEES_FILE, [])
    return data if isinstance(data, list) else []


def save_employees(employees: list) -> None:
    _write_json(EMPLOYEES_FILE, employees)


def load_attendance() -> dict:
    data = _read_json(ATTENDANCE_FILE, {})
    return data if isinstance(data, dict) else {}


def save_attendance(attendance: dict) -> None:
    _write_json(ATTENDANCE_FILE, attendance)


def load_profile() -> dict:
    data = _read_json(PROFILE_FILE, DEFAULT_PROFILE.copy())
    return data if isinstance(data, dict) else DEFAULT_PROFILE.copy()


def save_profile(profile: dict) -> None:
    _write_json(PROFILE_FILE, profile)
