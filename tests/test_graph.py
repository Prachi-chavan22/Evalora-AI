from uuid import uuid4

from langgraph.types import Command

from backend.graph import interview_graph
from backend.state import initialize_state


# Unique interview session
config = {
    "configurable": {
        "thread_id": str(uuid4())
    }
}


# Initialize interview
state = initialize_state(
    role="AI Engineer",
    topic="Natural Language Processing",
    difficulty="Medium",
    total_questions=3
)


# Start graph execution
result = interview_graph.invoke(
    state,
    config=config
)


# Continue while graph is interrupted
while "__interrupt__" in result:

    interrupt_data = result["__interrupt__"][0].value

    print("\n" + "=" * 50)

    print(
        "Question Number:",
        interrupt_data["question_number"]
    )

    print(
        "Difficulty:",
        interrupt_data["difficulty"]
    )

    print(
        "Question:",
        interrupt_data["question"]
    )

    answer = input("\nYour Answer: ").strip()

    while not answer:
        answer = input(
            "Please enter an answer: "
        ).strip()

    # Resume graph execution
    result = interview_graph.invoke(
        Command(resume=answer),
        config=config
    )

    # Display latest evaluation
    if result["history"]:

        evaluation = result["history"][-1]["evaluation"]

        print("\nScore:", evaluation.overall_score, "/10")
        print("Feedback:", evaluation.feedback)


# Display final results
print("\n" + "=" * 50)
print("FINAL INTERVIEW REPORT")
print("=" * 50)

print("\nOverall Score:", result["overall_score"], "/10")

print(
    result["final_report"].model_dump_json(indent=4)
)


# Validate workflow
assert result["interview_completed"] is True
assert result["question_count"] == 3
assert len(result["history"]) == 3
assert result["final_report"] is not None

print("\nLangGraph workflow test passed!")