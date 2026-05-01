import streamlit as st
from workout_engine import generate_workout_plan
from fpdf import FPDF

# -------------------------------
# PDF Export Function
# -------------------------------
def create_pdf(plan):
    import tempfile
    import os
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=10)
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    for day, exercises in plan.items():
        pdf.cell(200, 10, txt=day, ln=True)
        for ex in exercises:
            pdf.cell(200, 8, txt=f"- {ex}", ln=True)
        pdf.ln(5)

    fd, file_path = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    pdf.output(file_path)
    return file_path


# -------------------------------
# Streamlit UI
# -------------------------------
st.set_page_config(page_title="Workout Generator", layout="wide")

st.title("🏋️ AI Personalized Workout Generator")

# Sidebar Inputs
st.sidebar.header("User Details")

age = st.sidebar.number_input("Age", 10, 80)
gender = st.sidebar.selectbox("Gender", ["Male", "Female", "Other"])
height = st.sidebar.number_input("Height (cm)", 100, 220)
weight = st.sidebar.number_input("Weight (kg)", 30, 150)

goal = st.sidebar.selectbox(
    "Fitness Goal",
    ["Fat Loss", "Muscle Gain", "General Fitness"]
)

experience = st.sidebar.selectbox(
    "Experience Level",
    ["Beginner", "Intermediate", "Advanced"]
)

days = st.sidebar.slider("Workout Days per Week", 3, 6)

duration = st.sidebar.selectbox(
    "Time per Session",
    ["30 mins", "45 mins", "60 mins"]
)

workout_type = st.sidebar.radio("Workout Type", ["Home", "Gym"])

injuries = st.sidebar.text_input("Any Injuries / Limitations")
target_area = st.sidebar.selectbox(
    "Target Area",
    ["Full Body", "Upper Body", "Lower Body"]
)

# -------------------------------
# Generate Button
# -------------------------------
if st.sidebar.button("Generate Workout Plan"):

    user_data = {
        "age": age,
        "gender": gender,
        "height": height,
        "weight": weight,
        "goal": goal,
        "experience": experience,
        "days": days,
        "duration": duration,
        "workout_type": workout_type,
        "target_area": target_area,
        "injuries": injuries
    }

    result = generate_workout_plan(user_data)

    plan = result["plan"]
    insights = result["insights"]

    # -------------------------------
    # Display Plan
    # -------------------------------
    st.subheader("📅 Your Weekly Workout Plan")

    for day, exercises in plan.items():
        st.markdown(f"### {day}")
        for ex in exercises:
            st.write(f"- {ex}")

    # -------------------------------
    # Insights Section
    # -------------------------------
    st.subheader("📊 Insights")
    st.write(f"🔥 Estimated Calories Burned: {insights['estimated_calories']} kcal")
    st.write(f"💡 Tip: {insights['tip']}")

    # -------------------------------
    # PDF Export
    # -------------------------------
    pdf_file = create_pdf(plan)

    with open(pdf_file, "rb") as f:
        st.download_button(
            label="📥 Download Workout Plan as PDF",
            data=f,
            file_name="workout_plan.pdf",
            mime="application/pdf"
        )