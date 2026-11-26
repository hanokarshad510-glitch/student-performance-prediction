import streamlit as st
import sqlite3
import hashlib

def hash_password(password):
      return hashlib.sha256(password.encode()).hexdigest()

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    username TEXT UNIQUE,
    password TEXT
)
""")

conn.commit()

st.set_page_config(
    page_title="Student Performance System",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Academic Performance Prediction System")
st.write("Welcome to our AI-Based Student Performance System!")
st.sidebar.title("Student Account")

menu = st.sidebar.selectbox(
    "Choose Option",
    ["Signup", "Login"]
)

if menu == "Signup":
    st.subheader("Student Signup")
    new_username = st.text_input("Create Username", key="signup_user")
    new_password = st.text_input("Create Password", type="password", key="signup_pass")
    if st.button("Create Account"):
        hashed_password = hash_password(new_password)
        cursor.execute("INSERT INTO students (username, password) VALUES (?, ?)", (new_username,hashed_password))
        
        conn.commit()
        st.success("Account created!")
elif menu == "Login":
    st.subheader("Student Login")

    username = st.text_input("Enter Username")
    password = st.text_input("Enter Password", type="password")

    if st.button("Login"):
        hashed_password = hash_password(password)
        cursor.execute("SELECT * FROM students WHERE username=? AND password=?", (username, hashed_password))
        
        

        user = cursor.fetchone()

        if user:
            st.success("Login Successful! Welcome " + username)
        else:
            st.error("Invalid Username or Password")
elif menu == "Signup":
    st.subheader("Create New Account")
    new_name = st.text_input("Full Name")
    new_username = st.text_input("Create Username")
    new_password = st.text_input("Create Password", type="password")

    if st.button("Signup"):
        if new_name and new_username and new_password:
            try:
                cursor.execute(
                    "INSERT INTO students (name, username, password) VALUES (?, ?, ?)",
                    (new_name, new_username, new_password)
                )
                conn.commit()
                st.success("Account created successfully!")
            except sqlite3.IntegrityError:
                st.error("Username already exists!")
        else:
            st.warning("Please fill all fields.")

name = st.text_input("Enter Student Name", key="student_name")
attendance = st.number_input("Attendance (%)", 0, 100, key="attendance")
study_hours = st.number_input("Daily Study Hours", 0, 24, key="study_hours")
previous_marks = st.number_input("Previous Marks", 0, 100, key="previous_marks")

if st.button("Predict Performance"):

    score = (attendance * 0.4) + (previous_marks * 0.5) + (study_hours * 2)

    if score >= 70:
        st.success("High Performance")
    elif score >= 50:
        st.warning("Medium Performance")
    else:
        st.error("Low Performance")