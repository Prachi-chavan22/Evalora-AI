from backend.state import initialize_state
from pprint import pprint


state = initialize_state(
    role="AI Engineer",
    topic="Natural Language Processing",
    difficulty="Medium",
    total_questions=5
)

pprint(state)

assert state["question_count"] == 0
assert state["history"] == []
assert state["current_question"] is None
assert state["interview_completed"] is False
assert state["total_questions"] == 5

print("\nAll state initialization tests passed!")