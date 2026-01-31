import streamlit as st
from planner import generate_plan, weak_topics
from notes_ai import generate_notes
from database import save_progress, load_progress
from pdf_export import export_pdf
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Smart Study Assistant", layout="wide")

# LOGIN SYSTEM
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("🔐 Student Login")
    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login"):
        if user == "student" and pwd == "1234":
            st.session_state.logged_in = True
            st.success("Login Successful!")
        else:
            st.error("Invalid credentials")

    st.stop()

# MAIN APP
st.title("🤖 AI Smart Study Assistant Dashboard")

subjects = st.text_input("Enter subjects (DSA, OS, DBMS, Python)")
hours = st.slider("Daily Study Hours", 1, 12, 4)
topic = st.text_input("Enter topic for AI Notes")

if subjects.strip():
    subject_list = [s.strip() for s in subjects.split(",") if s.strip()]

    if st.button("📅 Generate Smart Study Plan"):
        plan = generate_plan(subject_list, hours)

        st.subheader("📅 Personalized Study Plan")
        for sub, time in plan.items():
            st.success(f"{sub} → {time} hrs/day")
            save_progress(sub, time)

        weak = weak_topics(subject_list)
        st.subheader("⚠️ Weak Subjects")
        st.warning(", ".join(weak))

        st.subheader("📈 Study Graph")
        plt.figure()
        plt.bar(plan.keys(), plan.values())
        plt.xticks(rotation=30)
        st.pyplot(plt)

        if st.button("📄 Export Plan as PDF"):
            pdf = export_pdf(plan)
            st.success(f"PDF Saved → {pdf}")

if topic.strip():
    if st.button("🧠 Generate AI Notes"):
        st.subheader("📘 AI Notes")
        st.text(generate_notes(topic))

# DASHBOARD
st.subheader("📊 Progress Tracker")
df = load_progress()

if not df.empty:
    st.dataframe(df)

    st.subheader("📊 Total Hours Per Subject")
    summary = df.groupby("Subject")["Hours"].sum()

    plt.figure()
    summary.plot(kind="bar")
    st.pyplot(plt)
