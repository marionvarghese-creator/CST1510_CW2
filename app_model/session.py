import streamlit as st


def init_session():
    """Make sure the three login values exist."""
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
        st.session_state["username"] = ""
        st.session_state["role"] = ""


def log_in(username, role):
    st.session_state["logged_in"] = True
    st.session_state["username"] = username
    st.session_state["role"] = role


def log_out():
    st.session_state["logged_in"] = False
    st.session_state["username"] = ""
    st.session_state["role"] = ""



def require_login():
    """Protect pages and display the logout button."""

    init_session()

    if not st.session_state["logged_in"]:
        st.warning("Please log in first: go to the Home page.")
        st.stop()

    # Display username and logout button at the top
    col1, col2 = st.columns([5, 1])

    with col1:
        st.write(f"Logged in as **{st.session_state['username']}**")

    with col2:
        if st.button("Logout", use_container_width=True, key="logout_button"):
            log_out()
            st.rerun()
