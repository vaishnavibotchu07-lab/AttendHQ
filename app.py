import datetime
import streamlit as st
from storage import load_attendance, load_employees, load_profile
from views import add_attendance, go_to, monthly_report, new_emp, profile, show_emp

st.set_page_config(
    page_title="AttendHQ — Employee Attendance",
    layout="wide",
)

if "active_view" not in st.session_state:
    st.session_state.active_view = "main"

if "employees" not in st.session_state:
    st.session_state.employees = load_employees()

if "attendance" not in st.session_state:
    st.session_state.attendance = load_attendance()

if "profile" not in st.session_state:
    st.session_state.profile = load_profile()

# Allow URL query params like ?view=profile to switch views cleanly
query_view = st.query_params.get("view")
if query_view in {"main", "new_emp", "show_empls", "add_attendance", "monthly_report", "profile"}:
    st.session_state.active_view = query_view


def inject_css():
    st.markdown(
        """
        <style>
            header[data-testid="stHeader"] { display: none; }
            .block-container {
                padding-top: 0 !important;
                padding-bottom: 2.5rem;
                max-width: 1240px;
            }

            .topnav {
                position: sticky;
                top: 0;
                z-index: 50;
                background: #FFFFFF;
                border-bottom: 1px solid #ECEEF5;
                padding: 0.85rem 2rem;
                margin: 0 -2rem 1.75rem -2rem;
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 1rem;
            }
            .nav-left {
                display: flex;
                align-items: center;
                gap: 1.5rem;
                flex-wrap: wrap;
            }
            .brand {
                display: flex;
                align-items: center;
                gap: 0.6rem;
                font-weight: 700;
                font-size: 1.15rem;
                color: #111827;
                text-decoration: none;
                padding-right: 1rem;
                border-right: 1px solid #E5E7EB;
            }
            .brand-box {
                width: 34px;
                height: 34px;
                border-radius: 9px;
                background: linear-gradient(135deg, #5B5CE6, #7C5CFA);
                display: grid;
                place-items: center;
                color: #fff;
                font-size: 1rem;
            }
            .nav-links {
                display: flex;
                align-items: center;
                gap: 0.35rem;
                flex-wrap: wrap;
            }
            .nav-link {
                text-decoration: none;
                color: #4B5563;
                font-size: 0.92rem;
                font-weight: 500;
                padding: 0.45rem 0.8rem;
                border-radius: 8px;
            }
            .nav-link:hover { background: #F3F4F6; color: #111827; }
            .nav-link.active {
                background: #EEF2FF;
                color: #4F46E5;
                font-weight: 600;
            }
            .nav-right {
                display: flex;
                align-items: center;
                gap: 0.85rem;
                color: #4B5563;
                font-size: 1rem;
            }
            .avatar {
                width: 34px;
                height: 34px;
                border-radius: 999px;
                background: #E0E7FF;
                color: #3730A3 !important;
                font-weight: 700;
                font-size: 0.85rem;
                display: grid;
                place-items: center;
                text-decoration: none !important;
            }
            .avatar:hover {
                background: #C7D2FE;
            }

            .hero {
                background: linear-gradient(100deg, #5B5CE6 0%, #6A5AE0 55%, #7C4DFF 100%);
                color: #FFFFFF;
                padding: 1.85rem 2.25rem;
                border-radius: 16px;
                margin-bottom: 1.25rem;
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 1rem;
                box-shadow: 0 10px 24px rgba(91, 92, 230, 0.18);
            }
            .hero h1 { margin: 0; font-size: 1.85rem; font-weight: 700; color: #FFF; }
            .hero p { margin: 0.35rem 0 0; color: rgba(255,255,255,0.9); font-size: 0.98rem; }
            .hero-btn {
                background: #FFFFFF;
                color: #3730A3 !important;
                text-decoration: none;
                font-weight: 600;
                font-size: 0.9rem;
                padding: 0.55rem 1rem;
                border-radius: 9px;
                white-space: nowrap;
            }

            .kpi-grid {
                display: grid;
                grid-template-columns: repeat(3, minmax(0, 1fr));
                gap: 1.15rem;
                margin-bottom: 1.6rem;
            }
            .kpi-card {
                background: #FFFFFF;
                border: 1px solid #E5E7EB;
                border-radius: 14px;
                padding: 1.2rem 1.35rem;
                box-shadow: 0 2px 8px rgba(17, 24, 39, 0.03);
            }
            .kpi-top {
                display: flex;
                align-items: center;
                gap: 0.55rem;
                color: #374151;
                font-weight: 600;
                font-size: 0.95rem;
                margin-bottom: 0.85rem;
            }
            .kpi-bottom {
                display: flex;
                align-items: baseline;
                justify-content: space-between;
                gap: 0.5rem;
            }
            .kpi-num { font-size: 1.9rem; font-weight: 700; color: #111827; }
            .kpi-sub { font-size: 0.9rem; color: #6B7280; margin-left: 0.25rem; }
            .pill-green { background: #DCFCE7; color: #15803D; font-size: 0.78rem; font-weight: 600; padding: 0.22rem 0.6rem; border-radius: 999px; }
            .pill-amber { background: #FEF3C7; color: #B45309; font-size: 0.78rem; font-weight: 600; padding: 0.22rem 0.6rem; border-radius: 999px; }

            .section-label {
                font-size: 0.78rem;
                font-weight: 700;
                letter-spacing: 0.08em;
                color: #6B7280;
                text-transform: uppercase;
                margin-bottom: 0.75rem;
            }
            .ws-grid {
                display: grid;
                grid-template-columns: repeat(4, minmax(0, 1fr));
                gap: 1.15rem;
            }
            .ws-card {
                background: #FFFFFF;
                border: 1px solid #E5E7EB;
                border-radius: 14px;
                padding: 1.25rem;
                display: flex;
                flex-direction: column;
                justify-content: space-between;
                min-height: 225px;
                box-shadow: 0 2px 8px rgba(17, 24, 39, 0.03);
            }
            .ws-title {
                display: flex;
                align-items: center;
                gap: 0.55rem;
                font-weight: 700;
                font-size: 1.05rem;
                color: #111827;
                margin-bottom: 0.55rem;
            }
            .ws-icon {
                width: 28px;
                height: 28px;
                border-radius: 7px;
                background: #EEF2FF;
                color: #4F46E5;
                display: grid;
                place-items: center;
                font-size: 0.9rem;
            }
            .ws-desc {
                color: #4B5563;
                font-size: 0.9rem;
                line-height: 1.45;
                margin-bottom: 1.15rem;
            }
            .ws-btn {
                display: block;
                text-align: center;
                background: #5B5CE6;
                color: #FFFFFF !important;
                text-decoration: none;
                font-weight: 600;
                font-size: 0.9rem;
                padding: 0.62rem 0.9rem;
                border-radius: 9px;
            }
            .ws-btn:hover { background: #4A4BD4; }

            @media (max-width: 960px) {
                .kpi-grid { grid-template-columns: 1fr; }
                .ws-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_topnav(active: str):
    def cls(name: str) -> str:
        return "nav-link active" if active == name else "nav-link"

    prof = st.session_state.profile
    initial = (prof.get("name") or "A")[0].upper()
    brand_name = prof.get("company") or "AttendHQ"
    tooltip = f"{prof.get('name', 'Admin')} ({prof.get('role', 'Employer')})"

    st.markdown(
        f"""
        <div class="topnav">
            <div class="nav-left">
                <a class="brand" href="?view=main" target="_self">
                    <span class="brand-box">▣</span>
                    <span>{brand_name}</span>
                </a>
                <div class="nav-links">
                    <a class="{cls('main')}" href="?view=main" target="_self">Dashboard</a>
                    <a class="{cls('show_empls')}" href="?view=show_empls" target="_self">Employees</a>
                    <a class="{cls('add_attendance')}" href="?view=add_attendance" target="_self">Attendance</a>
                    <a class="{cls('monthly_report')}" href="?view=monthly_report" target="_self">Reports</a>
                </div>
            </div>
            <div class="nav-right">
                <span title="Notifications">🔔</span>
                <a class="avatar" href="?view=profile" target="_self" title="{tooltip}">{initial}</a>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_main_interface():
    total_emp = len(st.session_state.employees)
    total_records = len(st.session_state.attendance)

    st.markdown(
        """
        <div class="hero">
            <div>
                <h1>Manage Attendance</h1>
                <p>Employee directory, daily attendance tracking, and monthly summary reports</p>
            </div>
            <a class="hero-btn" href="?view=add_attendance" target="_self">⚡ Quick Action</a>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="kpi-grid">
            <div class="kpi-card">
                <div class="kpi-top">👥 Total Employees</div>
                <div class="kpi-bottom">
                    <div><span class="kpi-num">{total_emp}</span></div>
                    <span class="pill-green">Active</span>
                </div>
            </div>
            <div class="kpi-card">
                <div class="kpi-top">✅ Attendance Records</div>
                <div class="kpi-bottom">
                    <div><span class="kpi-num">{total_records}</span><span class="kpi-sub">logged</span></div>
                    <span class="pill-green">Synced</span>
                </div>
            </div>
            <div class="kpi-card">
                <div class="kpi-top">🗓️ Workspace Modules</div>
                <div class="kpi-bottom">
                    <div><span class="kpi-num">4</span><span class="kpi-sub">views</span></div>
                    <span class="pill-amber">Ready</span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-label">Workspace</div>',
                unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="ws-grid">
            <div class="ws-card">
                <div>
                    <div class="ws-title"><span class="ws-icon">➕</span> New Emp</div>
                    <div class="ws-desc">Create a new employee profile, set schedule and department.</div>
                </div>
                <a class="ws-btn" href="?view=new_emp" target="_self">Open New Emp</a>
            </div>
            <div class="ws-card">
                <div>
                    <div class="ws-title"><span class="ws-icon">👥</span> Show Employees</div>
                    <div class="ws-desc">Browse, edit, and manage all {total_emp} registered staff profiles.</div>
                </div>
                <a class="ws-btn" href="?view=show_empls" target="_self">Open Show Employees</a>
            </div>
            <div class="ws-card">
                <div>
                    <div class="ws-title"><span class="ws-icon">🗓️</span> Add Attendance</div>
                    <div class="ws-desc">Mark Present, Absent, or Leave for any selected date.</div>
                </div>
                <a class="ws-btn" href="?view=add_attendance" target="_self">Open Add Attendance</a>
            </div>
            <div class="ws-card">
                <div>
                    <div class="ws-title"><span class="ws-icon">📊</span> Monthly Report</div>
                    <div class="ws-desc">View and export monthly attendance summary and analytics.</div>
                </div>
                <a class="ws-btn" href="?view=monthly_report" target="_self">Open Monthly Report</a>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


inject_css()
view = st.session_state.active_view
render_topnav(view)

if view == "main":
    show_main_interface()
elif view == "new_emp":
    new_emp.render()
elif view == "show_empls":
    show_emp.render()
elif view == "add_attendance":
    add_attendance.render()
elif view == "monthly_report":
    monthly_report.render()
elif view == "profile":
    profile.render()
else:
    st.session_state.active_view = "main"
    show_main_interface()
