import streamlit as st
import requests
from datetime import date

API = "http://127.0.0.1:8000"

if "token" not in st.session_state:
    st.session_state.token = None

if "mode" not in st.session_state:
    st.session_state.mode = "login"   

if not st.session_state.token:

    st.title("Task Manager")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Login"):
            st.session_state.mode = "login"

    with col2:
        if st.button("New User Signup"):
            st.session_state.mode = "signup"

    st.divider()

    if st.session_state.mode == "login":
        st.subheader("Login")

        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Login Now"):
            res = requests.post(f"{API}/login",json={"email": email, "password": password}).json()
            st.session_state.token = res["access_token"]
            st.rerun()

    else:
        st.subheader("Create New Account")

        new_email = st.text_input("Email")
        new_password = st.text_input("Password", type="password")

        if st.button("Signup"):
            requests.post(f"{API}/signup",json={"email": new_email, "password": new_password} )
            st.success("Account created! Please login.")
            st.session_state.mode = "login"

else:
    st.title("Task Manager")

    with st.form("create"):
        title = st.text_input("Title")
        desc = st.text_area("Description")
        due = st.date_input("Due Date", date.today())
        priority = st.selectbox("Priority", ["Low", "Medium", "High"])
        submit = st.form_submit_button("Create Task")

        if submit:
            requests.post(
                f"{API}/tasks/",
                params={"token": st.session_state.token},
                json={
                    "title": title,
                    "description": desc,
                    "due_date": str(due),
                    "priority": priority} )

    tasks = requests.get(f"{API}/tasks/",params={"token": st.session_state.token} ).json()

    st.table(tasks)

    if st.button("Logout"):
        st.session_state.token = None
        st.session_state.mode = "login"
        st.rerun()
