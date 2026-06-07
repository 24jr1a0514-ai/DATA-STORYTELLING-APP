import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(page_title="Student Placement Story", layout="wide")

# Load Dataset
df = pd.read_csv("student_placement_career_success_dataset.csv")

# Title
st.title("🎓 Student Placement & Career Success Storytelling App")

# Introduction
st.header("📖 Dataset Introduction")

st.write("""
This project analyzes the Student Placement & Career Success Dataset.
The goal is to understand how academic performance, internships,
skills, and learning habits influence placement outcomes and salary packages.
""")

# Dataset Overview
st.header("📊 Dataset Overview")

st.write("Dataset Shape:", df.shape)
st.dataframe(df.head())

# Story Section 1
st.header("1️⃣ Student Distribution by Branch")

branch_count = df["branch"].value_counts().reset_index()
branch_count.columns = ["Branch", "Count"]

fig1 = px.bar(
    branch_count,
    x="Branch",
    y="Count",
    title="Number of Students in Each Branch"
)

st.plotly_chart(fig1, use_container_width=True)

st.info(
    "Insight: Student enrollment varies across different branches."
)

# Story Section 2
st.header("2️⃣ Placement Status Across Branches")

fig2 = px.histogram(
    df,
    x="branch",
    color="placement_status",
    barmode="group",
    title="Placement Status by Branch"
)

st.plotly_chart(fig2, use_container_width=True)

st.info(
    "Insight: Placement outcomes differ among academic branches."
)

# Story Section 3
st.header("3️⃣ CGPA vs Salary")

fig3 = px.scatter(
    df,
    x="cgpa",
    y="salary_lpa",
    color="branch",
    title="Relationship Between CGPA and Salary"
)

st.plotly_chart(fig3, use_container_width=True)

st.info(
    "Insight: Students with higher CGPA often receive better salary packages."
)

# Story Section 4
st.header("4️⃣ Internships vs Salary")

fig4 = px.box(
    df,
    x="internships_completed",
    y="salary_lpa",
    title="Impact of Internships on Salary"
)

st.plotly_chart(fig4, use_container_width=True)

st.info(
    "Insight: Internship experience can positively influence salary outcomes."
)

# Story Section 5
st.header("5️⃣ Study Hours vs Stress Level")

fig5 = px.scatter(
    df,
    x="study_hours_daily",
    y="stress_level",
    color="gender",
    title="Study Hours and Stress Level"
)

st.plotly_chart(fig5, use_container_width=True)

st.info(
    "Insight: Study habits and stress levels appear to be connected."
)

# Findings
st.header("🔍 Key Findings")

st.write("""
- Academic performance plays an important role in salary outcomes.
- Internship experience improves employability.
- Placement rates vary among branches.
- Practical learning and projects help students succeed.
- Maintaining a balance between study and well-being is important.
""")

# Conclusion
st.header("🏁 Conclusion")

st.success("""
Students who focus on academics, internships, skill development,
and continuous learning are more likely to achieve successful
placement outcomes and higher salary packages.
""")