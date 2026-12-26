# AttendHQ — Employee Attendance & HR Management

A clean, SaaS-style Employee Attendance & HR Management web application built with **Python** and **Streamlit**.

**Live Demo:** [https://attendhq.streamlit.app](https://attendhq.streamlit.app)  
**Source Code:** [https://github.com/vaishnavibotchu07-lab/AttendHQ](https://github.com/vaishnavibotchu07-lab/AttendHQ)

> **Note:** All records shown in the live demo and repository are **dummy data** created for showcase and portfolio purposes.

---

## Features

- **Dashboard Overview:** Clean KPI cards (Total Employees, Attendance Records, Workspace Modules) and quick-access navigation.
- **Employee Management:** Add new employee profiles and browse/manage existing staff records (including department and salary details).
- **Daily Attendance Tracking:** Mark daily status (`Present`, `Absent`, or `Leave`) for any selected date.
- **Monthly Reports:** View monthly attendance summaries and analytics.
- **Admin Profile:** Configurable workspace/admin profile page.
- **Local JSON Persistence:** Lightweight storage layer in `storage.py` reading/writing JSON files in `data/`.

---

## Tech Stack

- **Language:** Python
- **Framework:** Streamlit
- **Storage:** Local JSON files (`data/`)

---

## Project Structure

```text
AttendHQ/
├── .streamlit/          # Streamlit theme & app configuration
├── data/                # Local JSON data files (dummy dataset)
├── views/               # Multi-page view modules
│   ├── __init__.py
│   ├── add_attendance.py
│   ├── monthly_report.py
│   ├── new_emp.py
│   ├── profile.py
│   └── show_emp.py
├── app.py               # Main entry point & navigation
├── storage.py           # JSON read/write helpers
├── requirements.txt     # Python dependencies
└── .gitignore           # Excludes __pycache__ and local secrets
```

---

## Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/vaishnavibotchu07-lab/AttendHQ.git
   cd AttendHQ
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app:**
   ```bash
   streamlit run app.py
   ```

---

## Deployment Note

This app is deployed on **Streamlit Community Cloud**. Because it uses local JSON files for persistence, any edits made on the public demo may reset when the container restarts or sleeps.