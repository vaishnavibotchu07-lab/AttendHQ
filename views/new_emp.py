import datetime
import streamlit as st
from storage import save_employees
from views import render_top_bar


def render():
    render_top_bar("New Emp")

    with st.form("employee_form", clear_on_submit=True):
        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input("1. Name", placeholder="e.g., Ramesh Kumar")
            father_name = st.text_input(
                "2. Father Name", placeholder="e.g., Suresh Kumar")
            address = st.text_area(
                "3. Address", placeholder="Enter residential address", height=105)
            phone = st.text_input("4. Phone", placeholder="e.g., 9876543210")
            email = st.text_input(
                "5. Email", placeholder="e.g., ramesh@example.com")

        with col2:
            dob = st.date_input(
                "6. DOB",
                value=datetime.date(1995, 1, 1),
                min_value=datetime.date(1950, 1, 1),
                max_value=datetime.date.today()
            )
            join_date = st.date_input(
                "7. Join Date",
                value=datetime.date.today()
            )
            department = st.selectbox(
                "8. Department",
                ["Operations", "Administration",
                    "Maintenance", "Logistics", "Accounts"]
            )
            salary = st.number_input(
                "9. Salary (per annum)",
                min_value=0.0,
                step=500.0,
                format="%.2f"
            )

        submitted = st.form_submit_button("Save Employee")

        if submitted:
            if not name.strip():
                st.error("Name is required!")
            else:
                emp_key = (
                    f"{name.strip()} ({phone.strip()})"
                    if phone.strip()
                    else f"{name.strip()} #{len(st.session_state.employees) + 1}"
                )
                st.session_state.employees.append({
                    "Employee Key": emp_key,
                    "Name": name.strip(),
                    "Father Name": father_name.strip(),
                    "Address": address.strip(),
                    "Phone": phone.strip(),
                    "Email": email.strip(),
                    "DOB": str(dob),
                    "Join Date": str(join_date),
                    "Department": department,
                    "Salary": salary
                })
                save_employees(st.session_state.employees)
                st.success(f"Added and saved {name.strip()}!")
