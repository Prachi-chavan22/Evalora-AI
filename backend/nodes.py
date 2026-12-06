from backend.llm import llm

from backend.state import InterviewState

from backend.schemas import (
    InterviewQuestion,
    AnswerEvaluation,
    InterviewReport
)

from backend.prompts import (
    QUESTION_PROMPT,
    EVALUATION_PROMPT,
    FOLLOW_UP_PROMPT,
    REPORT_PROMPT
)

question_chain = (
    QUESTION_PROMPT
    | llm.with_structured_output(InterviewQuestion)
)

evaluation_chain = (
    EVALUATION_PROMPT
    | llm.with_structured_output(AnswerEvaluation)
)

follow_up_chain = (
    FOLLOW_UP_PROMPT
    | llm.with_structured_output(InterviewQuestion)
)

report_chain = (
    REPORT_PROMPT
    | llm.with_structured_output(InterviewReport)
)

def generate_question(state: InterviewState) -> dict:

    previous_questions = [
        record["question"].question
        for record in state["history"]
    ]

    history = "\n".join(previous_questions)

    if not history:
        history = "No previous questions"

    # Generate a contextual follow-up question
    if state["follow_up_required"] and state["history"]:

        last_record = state["history"][-1]

        question = follow_up_chain.invoke({
            "role": state["role"],
            "topic": state["topic"],
            "difficulty": state["difficulty"],
            "previous_question": last_record["question"].question,
            "candidate_answer": last_record["answer"],
            "feedback": last_record["evaluation"].feedback,
            "weaknesses": last_record["evaluation"].weaknesses,
            "history": history
        })

    # Generate a normal interview question
    else:

        question = question_chain.invoke({
            "role": state["role"],
            "topic": state["topic"],
            "difficulty": state["difficulty"],
            "history": history
        })

    return {
        "current_question": question,
        "current_answer": "",
        "current_evaluation": None,
        "follow_up_required": False
    }

def evaluate_answer(state: InterviewState) -> dict:

    question = state["current_question"]
    answer = state["current_answer"]

    if question is None:
        raise ValueError("No interview question available")

    if not answer.strip():
        raise ValueError("Candidate answer cannot be empty")

    evaluation = evaluation_chain.invoke({
        "role": state["role"],
        "difficulty": question.difficulty,
        "question": question.question,
        "expected_answer": question.expected_answer,
        "candidate_answer": answer
    })

    # Create interview record
    record = {
        "question": question,
        "answer": answer,
        "evaluation": evaluation
    }

    # Update interview history
    updated_history = state["history"] + [record]

    # Calculate average interview score
    overall_score = round(
        sum(
            item["evaluation"].overall_score
            for item in updated_history
        ) / len(updated_history),
        2
    )

    return {
        "current_evaluation": evaluation,
        "history": updated_history,
        "question_count": len(updated_history),
        "overall_score": overall_score,
        "follow_up_required": evaluation.follow_up_required
    }

def adaptive_decision(state: InterviewState) -> dict:

    # Check whether interview is completed
    if state["question_count"] >= state["total_questions"]:
        return {
            "interview_completed": True,
            "follow_up_required": False
        }

    evaluation = state["current_evaluation"]

    if evaluation is None:
        raise ValueError("Answer evaluation is missing")

    score = evaluation.overall_score

    levels = ["Easy", "Medium", "Hard"]

    current_index = levels.index(state["difficulty"])

    # Increase difficulty
    if score >= 8:
        new_index = min(current_index + 1, 2)

    # Decrease difficulty
    elif score < 5:
        new_index = max(current_index - 1, 0)

    # Maintain difficulty
    else:
        new_index = current_index

    return {
        "difficulty": levels[new_index],
        "interview_completed": False,
        "follow_up_required": evaluation.follow_up_required
    }

def generate_report(state: InterviewState) -> dict:

    if not state["history"]:
        raise ValueError("Interview history is empty")

    history_details = []

    for index, record in enumerate(state["history"], start=1):

        evaluation = record["evaluation"]

        details = f"""
        Question {index}: {record["question"].question}
        Difficulty: {record["question"].difficulty}
        Candidate Answer: {record["answer"]}
        Score: {evaluation.overall_score}/10
        Feedback: {evaluation.feedback}
        Strengths: {evaluation.strengths}
        Weaknesses: {evaluation.weaknesses}
        """

        history_details.append(details)

    report = report_chain.invoke({
        "role": state["role"],
        "topic": state["topic"],
        "question_count": state["question_count"],
        "overall_score": state["overall_score"],
        "history": "\n".join(history_details)
    })

    return {
        "final_report": report,
        "interview_completed": True
    }

