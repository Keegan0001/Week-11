import streamlit as st
import bcrypt

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

def register(username, password):
    if username in st.session_state.users:
        return False
    st.session_state.users[username] = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    return True

def login(username, password):
    hashed = st.session_state.users.get(username)
    if hashed is None:
        return False
    return bcrypt.checkpw(password.encode(), hashed)

def require_login():
    """Stop the rest of the page from running unless logged in."""
    if not st.session_state.logged_in:
        st.warning("Please log in to see this page.")
        st.stop()  

with st.form("register_form"):
    new_username = st.text_input("Choose a username")
    new_password = st.text_input("Choose a password", type="password")
    submitted = st.form_submit_button("Register")

if submitted:
    if register(new_username, new_password):
        st.success(f"Registered {new_username}.")
    else:
        st.error("That username is already taken.")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        login_submitted = st.form_submit_button("Log in")

    if login_submitted:
        if login(username, password):
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Incorrect login.")
else:
    st.success("You are logged in.")

require_login()

st.write("Protected page")