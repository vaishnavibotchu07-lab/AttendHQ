import streamlit as st
from views import render_top_bar


def render():
    render_top_bar("Show Emp")

    if st.session_state.employees:
        st.caption(f"Total Employees: {len(st.session_state.employees)}")
        display_cols = [
            "Name", "Father Name", "Address", "Phone",
            "Email", "DOB", "Join Date", "Department", "Salary"
        ]
        st.dataframe(
            [{col: emp.get(col, "") for col in display_cols}
                for emp in st.session_state.employees],
            use_container_width=True
        )
    else:
        st.info(
            "No employees added yet. Click '← Main Interface' and open 'New Emp' to add employees.")
