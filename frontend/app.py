import sys
from pathlib import Path
from uuid import uuid4

import streamlit as st
import pandas as pd

from langgraph.types import Command

# Add project root to Python path
ROOT_DIR = Path(__file__).resolve().parents[1]

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from backend.graph import build_graph
from backend.state import initialize_state


st.set_page_config(
    page_title="Evalora AI",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.stButton > button {
    width: 100%;
    border-radius: 10px;
    font-weight: 600;
    min-height: 45px;
}

[data-testid="stMetric"] {
    border: 1px solid #64748b55;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stTextArea"] textarea {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

defaults = {
    "stage": "setup",
    "graph": None,
    "config": None,
    "result": None,
    "error": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

def start_interview(role, topic, difficulty, total_questions):

    st.session_state.graph = build_graph()

    st.session_state.config = {
        "configurable": {
            "thread_id": str(uuid4())
        }
    }

    state = initialize_state(
        role=role,
        topic=topic,
        difficulty=difficulty,
        total_questions=total_questions
    )

    st.session_state.result = (
        st.session_state.graph.invoke(
            state,
            config=st.session_state.config
        )
    )

    st.session_state.stage = "interview"
    st.session_state.error = None


def submit_answer(answer):

    result = st.session_state.graph.invoke(
        Command(resume=answer),
        config=st.session_state.config
    )

    st.session_state.result = result

    if (
        result.get("interview_completed")
        and result.get("final_report") is not None
    ):
        st.session_state.stage = "report"

    st.session_state.error = None


def restart_interview():

    for key, value in defaults.items():
        st.session_state[key] = value

    st.rerun()

with st.sidebar:

    st.title("🎯 Evalora AI")

    st.caption("Adaptive GenAI Interview Coach")

    st.divider()

    st.subheader("Navigation")

    st.write("1. Configure Interview")
    st.write("2. Technical Interview")
    st.write("3. Performance Report")

    st.divider()

    if st.session_state.result is not None:

        result = st.session_state.result

        st.subheader("Current Session")

        st.write("**Role:**", result["role"])
        st.write("**Topic:**", result["topic"])
        st.write("**Difficulty:**", result["difficulty"])

        st.write(
            "**Completed:**",
            f'{result["question_count"]}/{result["total_questions"]}'
        )

        st.progress(
            result["question_count"] /
            result["total_questions"]
        )

        st.metric(
            "Current Score",
            f'{result["overall_score"]:.2f}/10'
        )

    st.divider()

    if st.button("🔄 New Interview"):
        restart_interview()

    st.caption("Powered by LangGraph and Groq")

def render_setup():

    st.title("🎯 Evalora AI")

    st.subheader("Your Personal AI Interview Coach")

    st.write(
        "Practice technical interviews with an intelligent "
        "AI interviewer that adapts to your performance."
    )

    st.divider()

    st.header("Configure Your Interview")

    with st.form("interview_setup"):

        col1, col2 = st.columns(2)

        with col1:

            role = st.selectbox(
                "Target Job Role",
                [
                    "AI Engineer",
                    "Machine Learning Engineer",
                    "Data Scientist",
                    "GenAI Engineer",
                    "Data Engineer",
                    "Python Developer",
                    "Software Engineer",
                    "DevOps Engineer",
                    "Custom Role"
                ]
            )

            if role == "Custom Role":
                # Custom role is entered below outside
                # conditional form logic.
                pass

            custom_role = st.text_input(
                "Custom role (if selected)"
            )

            difficulty = st.selectbox(
                "Initial Difficulty",
                ["Easy", "Medium", "Hard"],
                index=1
            )

        with col2:

            topic = st.text_input(
                "Technical Topic",
                placeholder="e.g. NLP, RAG, Python, SQL"
            )

            total_questions = st.slider(
                "Number of Questions",
                min_value=3,
                max_value=15,
                value=5
            )

        submitted = st.form_submit_button(
            "🚀 Start Interview",
            type="primary"
        )

    if submitted:

        selected_role = (
            custom_role.strip()
            if role == "Custom Role"
            else role
        )

        if not selected_role or not topic.strip():

            st.warning(
                "Please enter a valid job role and topic."
            )

        else:

            try:

                with st.spinner(
                    "Preparing your interview..."
                ):

                    start_interview(
                        selected_role,
                        topic.strip(),
                        difficulty,
                        total_questions
                    )

                st.rerun()

            except Exception:

                st.error(
                    "Unable to start the interview. "
                    "Check your API configuration and try again."
                )

    st.divider()

    st.subheader("Why Evalora AI?")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("### 🧠 Adaptive Questions")
        st.write(
            "Questions adapt to your technical knowledge."
        )

    with c2:
        st.markdown("### 📊 Instant Evaluation")
        st.write(
            "Receive detailed scores and personalized feedback."
        )

    with c3:
        st.markdown("### 🎯 Personalized Report")
        st.write(
            "Identify knowledge gaps and topics to improve."
        )

def render_evaluation(evaluation):

    st.subheader("Answer Evaluation")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Correctness",
        f"{evaluation.correctness}/10"
    )

    c2.metric(
        "Relevance",
        f"{evaluation.relevance}/10"
    )

    c3.metric(
        "Clarity",
        f"{evaluation.clarity}/10"
    )

    c4.metric(
        "Technical Depth",
        f"{evaluation.technical_depth}/10"
    )

    st.metric(
        "Answer Score",
        f"{evaluation.overall_score:.2f}/10"
    )

    st.markdown("#### Feedback")

    st.write(evaluation.feedback)

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### Strengths")

        for strength in evaluation.strengths:
            st.success(strength)

        if not evaluation.strengths:
            st.caption("No specific strengths identified.")

    with col2:

        st.markdown("#### Areas for Improvement")

        for weakness in evaluation.weaknesses:
            st.warning(weakness)

    st.markdown("#### Improvement Suggestions")

    for suggestion in evaluation.improvement_suggestions:
        st.write("•", suggestion)

def render_interview():

    result = st.session_state.result

    st.title("💬 Technical Interview")

    if st.session_state.error:

        st.error(st.session_state.error)

        st.info(
            "Please start a new interview using the sidebar."
        )

        return

    completed = result["question_count"]
    total = result["total_questions"]

    st.progress(completed / total)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Question",
        f"{completed + 1}/{total}"
    )

    col2.metric(
        "Difficulty",
        result["difficulty"]
    )

    col3.metric(
        "Average Score",
        f'{result["overall_score"]:.2f}/10'
    )

    # Display previous answer evaluation
    if result["history"]:

        last_record = result["history"][-1]

        with st.expander(
            "📊 Previous Answer Feedback",
            expanded=True
        ):

            st.write(
                "**Question:**",
                last_record["question"].question
            )

            render_evaluation(
                last_record["evaluation"]
            )

    st.divider()

    interrupts = result.get("__interrupt__", [])

    if not interrupts:

        st.error(
            "The interview is not waiting for an answer."
        )

        return

    question_data = interrupts[0].value

    st.subheader(
        f'Question {question_data["question_number"]}'
    )

    st.caption(
        f'Topic: {question_data["topic"]} | '
        f'Difficulty: {question_data["difficulty"]}'
    )

    st.info(question_data["question"])

    with st.form(
        key=f"answer_form_{completed}"
    ):

        answer = st.text_area(
            "Your Answer",
            height=200,
            placeholder="Type your technical answer here..."
        )

        submitted = st.form_submit_button(
            "Submit Answer",
            type="primary"
        )

    if submitted:

        if not answer.strip():

            st.warning(
                "Please enter an answer before submitting."
            )

        else:

            try:

                with st.spinner(
                    "Evaluating your answer..."
                ):

                    submit_answer(answer.strip())

                st.rerun()

            except Exception:

                st.session_state.error = (
                    "The interview workflow encountered an error. "
                    "Please start a new interview."
                )

                st.rerun()

def render_report():

    result = st.session_state.result
    report = result["final_report"]

    st.title("📊 Interview Performance Report")

    st.success("Interview completed successfully!")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Overall Score",
        f'{result["overall_score"]:.2f}/10'
    )

    col2.metric(
        "Questions Completed",
        result["question_count"]
    )

    col3.metric(
        "Final Difficulty",
        result["history"][-1]["question"].difficulty
    )

    st.divider()

    st.subheader("Performance Summary")

    st.write(report.performance_summary)

    # Prepare chart data
    chart_data = []

    for index, record in enumerate(
        result["history"], start=1
    ):

        chart_data.append({
            "Question": f"Q{index}",
            "Score": record["evaluation"].overall_score,
            "Difficulty": record["question"].difficulty
        })

    df = pd.DataFrame(chart_data)

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Question-wise Scores")

        st.bar_chart(
            df.set_index("Question")["Score"]
        )

    with col2:

        st.subheader("Performance Trend")

        st.line_chart(
            df.set_index("Question")["Score"]
        )

    st.subheader("Difficulty Progression")

    difficulty_map = {
        "Easy": 1,
        "Medium": 2,
        "Hard": 3
    }

    df["Difficulty Level"] = (
        df["Difficulty"].map(difficulty_map)
    )

    st.line_chart(
        df.set_index("Question")["Difficulty Level"]
    )

    st.caption("1 = Easy | 2 = Medium | 3 = Hard")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("💪 Strengths")

        for strength in report.strengths:
            st.success(strength)

        if not report.strengths:
            st.caption("No specific strengths identified.")

    with col2:

        st.subheader("⚠️ Weaknesses")

        for weakness in report.weaknesses:
            st.warning(weakness)

    st.subheader("📚 Recommended Topics")

    for index, topic in enumerate(
        report.recommended_topics, start=1
    ):

        st.write(f"{index}. {topic}")

    st.subheader("🎯 Final Feedback")

    st.write(report.final_feedback)

    st.divider()

    st.subheader("Detailed Interview History")

    for index, record in enumerate(
        result["history"], start=1
    ):

        evaluation = record["evaluation"]

        with st.expander(
            f"Question {index} | "
            f"{record['question'].difficulty} | "
            f"Score: {evaluation.overall_score}/10"
        ):

            st.markdown("**Interview Question**")

            st.write(record["question"].question)

            st.markdown("**Your Answer**")

            st.write(record["answer"])

            render_evaluation(evaluation)

    st.divider()

    st.download_button(
        label="📥 Download Interview Report",
        data=report.model_dump_json(indent=4),
        file_name="evalora_interview_report.json",
        mime="application/json"
    )

    if st.button(
        "Start Another Interview",
        type="primary"
    ):

        restart_interview()

if st.session_state.stage == "setup":

    render_setup()

elif st.session_state.stage == "interview":

    render_interview()

elif st.session_state.stage == "report":

    render_report()

