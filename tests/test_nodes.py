from backend.state import initialize_state

from backend.nodes import (
    generate_question,
    evaluate_answer,
    adaptive_decision,
    generate_report
)


# Initialize interview
state = initialize_state(
    role="AI Engineer",
    topic="Natural Language Processing",
    difficulty="Easy",
    total_questions=2
)


while not state["interview_completed"]:

    # Generate question
    state.update(generate_question(state))

    print("\n" + "=" * 50)

    print("Question:", state["question_count"] + 1)
    print("Difficulty:", state["current_question"].difficulty)
    print("Question:", state["current_question"].question)

    # Receive candidate answer
    state["current_answer"] = input("\nYour Answer: ")

    # Evaluate answer
    state.update(evaluate_answer(state))

    evaluation = state["current_evaluation"]

    print("\nScore:", evaluation.overall_score, "/10")
    print("Feedback:", evaluation.feedback)
    print("Strengths:", evaluation.strengths)
    print("Weaknesses:", evaluation.weaknesses)

    # Adaptive decision
    state.update(adaptive_decision(state))

    if not state["interview_completed"]:
        print("Next Difficulty:", state["difficulty"])


# Generate final report
state.update(generate_report(state))

print("\n" + "=" * 50)
print("FINAL INTERVIEW REPORT")
print("=" * 50)

print("\nOverall Score:", state["overall_score"], "/10")

print(state["final_report"].model_dump_json(indent=4))

assert state["question_count"] == state["total_questions"]
assert state["interview_completed"] is True
assert state["final_report"] is not None

print("\nInterview workflow test passed!")