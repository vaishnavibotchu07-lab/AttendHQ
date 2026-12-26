import datetime
import streamlit as st
from storage import save_attendance
from views import render_top_bar


def render():
    render_top_bar("Add Attendance")

    if not st.session_state.employees:
        st.warning("No employees registered. Add employees.")
        return

    selected_date = st.date_input("Select Date", value=datetime.date.today())
    date_key = str(selected_date)

    if date_key not in st.session_state.attendance:
        st.session_state.attendance[date_key] = {}

    with st.form("attendance_form"):
        updated_statuses = {}
        options = ["Present", "Absent", "Leave"]

        for idx, emp in enumerate(st.session_state.employees):
            key = emp["Employee Key"]
            current_status = st.session_state.attendance[date_key].get(
                key, "Present")
            default_idx = options.index(
                current_status) if current_status in options else 0

            c1, c2, c3 = st.columns([3, 2, 3])
            with c1:
                st.write(f"**{emp['Name']}**")
            with c2:
                st.write(emp["Department"])
            with c3:
                updated_statuses[key] = st.radio(
                    f"Status for {key}",
                    options,
                    index=default_idx,
                    horizontal=True,
                    label_visibility="collapsed",
                    key=f"att_{date_key}_{idx}_{key}"
                )

        if st.form_submit_button("Save Attendance"):
            st.session_state.attendance[date_key].update(updated_statuses)
            save_attendance(st.session_state.attendance)
            st.success(f"Attendance for {date_key} saved to local file!")
