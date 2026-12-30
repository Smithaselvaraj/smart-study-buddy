from ai_engine import generate_response
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Smart Study Buddy AI",
    page_icon="🎓",
    layout="wide"
)

# Main heading
st.title("🎓 Smart Study Buddy AI")

st.write("Your personal AI-powered learning assistant.")

# Sidebar
st.sidebar.title("Learning Tools")

feature = st.sidebar.selectbox(
    "Choose a feature",
    [
        "AI Tutor",
        "Quiz Generator",
        "Study Notes",
        "Doubt Solver"
    ]
)

# Main section
st.header(feature)

topic = st.text_input(
    "Enter your topic",
    placeholder="Example: Artificial Intelligence"
)

level = st.selectbox(
    "Select difficulty level",
    ["Beginner", "Intermediate", "Advanced"]
)


if st.button("Generate", type="primary"):

    if topic.strip():

        prompt = f"""
        Feature: {feature}
        Topic: {topic}
        Difficulty: {level}

        Generate an appropriate educational response.
        If it is a quiz, include 5 questions and their answers.
        If it is notes, use headings and bullet points.
        If it is a doubt, explain with examples.
        """

        with st.spinner("Your AI tutor is thinking..."):

            answer = generate_response(prompt)

        st.markdown("### 📚 Your AI Response")
        st.write(answer)

    else:
        st.warning("Please enter a topic.")

