from backend.prompts import (
    QUESTION_PROMPT,
    EVALUATION_PROMPT,
    FOLLOW_UP_PROMPT,
    REPORT_PROMPT
)


response = QUESTION_PROMPT.invoke({
    "role": "AI Engineer",
    "topic": "Natural Language Processing",
    "difficulty": "Medium",
    "history": "No previous questions"
})

for message in response.messages:
    print(f"\n{message.type.upper()} MESSAGE:")
    print(message.content)


assert set(QUESTION_PROMPT.input_variables) == {
    "role", "topic", "difficulty", "history"
}

assert set(EVALUATION_PROMPT.input_variables) == {
    "role", "difficulty", "question",
    "expected_answer", "candidate_answer"
}

assert set(FOLLOW_UP_PROMPT.input_variables) == {
    "role", "topic", "difficulty",
    "previous_question", "candidate_answer",
    "feedback", "weaknesses", "history"
}

assert set(REPORT_PROMPT.input_variables) == {
    "role", "topic", "question_count",
    "overall_score", "history"
}

print("\nAll prompt template tests passed!")