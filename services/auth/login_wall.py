
import streamlit as st


def render_login_wall():

    # Check whether user is already logged in
    if st.session_state.get("user_id") is not None:
        return True

    st.title("🏋️‍♂️ AI Real-Time Gym Trainer")
    st.markdown("### Welcome! Please enter a username to continue.")

    with st.form(key="login_form", clear_on_submit=False):

        username = st.text_input(
            "Name (Unique)",
            placeholder="Enter your Unique Name e.g. niteshpandit"
        )

        submit_button = st.form_submit_button(
            label="Start Session",
            width="stretch"
        )

        if submit_button:
            if not username:
                st.error("Name cannot be empty. Please enter a unique name.")
                return False
            st.session_state["user_id"] = username
            st.session_state["user_id"] = "1"

            st.rerun()
                

    return False
