import streamlit as st
from storage import save_profile
from views import render_top_bar


def render():
    render_top_bar("Employer Profile")

    profile = st.session_state.profile

    with st.container(border=True):
        st.subheader("Account Details")
        with st.form("employer_profile_form"):
            name = st.text_input(
                "Full Name", value=profile.get("name", "Admin"))
            role = st.text_input(
                "Role / Title", value=profile.get("role", "Employer"))
            company = st.text_input(
                "Company Name", value=profile.get("company", "AttendHQ"))
            email = st.text_input("Email (optional)",
                                  value=profile.get("email", ""))

            submitted = st.form_submit_button("Save Profile", type="primary")
            if submitted:
                updated = {
                    "name": name.strip() or "Admin",
                    "role": role.strip() or "Employer",
                    "company": company.strip() or "AttendHQ",
                    "email": email.strip(),
                }
                st.session_state.profile = updated
                save_profile(updated)
                st.success("Profile saved!")
                st.rerun()
