import streamlit as st

# ---------------- LOGIN FUNCTION ---------------- #

def login():

    st.title("🔐 Admin Login")

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        if (
            username == "admin"
            and password == "admin123"
        ):

            st.session_state["logged_in"] = True

            st.success("Login Successful 🎉")

            st.rerun()

        else:

            st.error("Invalid username or password")


# ---------------- LOGOUT FUNCTION ---------------- #

def logout():

    st.session_state["logged_in"] = False

    st.success("Logged out successfully")