import streamlit as st


def go_to(view_name: str):
    st.session_state.active_view = view_name
    st.query_params.clear()
    st.rerun()


def render_top_bar(title: str):
    col_back, col_title = st.columns([1.5, 8.5])
    with col_back:
        if st.button("Main Interface", use_container_width=True):
            go_to("main")
    with col_title:
        st.title(title)
    st.divider()
