from typing import TypedDict, List, Literal, Optional
from backend.schemas import (
    InterviewQuestion,
    AnswerEvaluation,
    InterviewReport
)


# Stores one completed interview interaction
class InterviewRecord(TypedDict):

    question: InterviewQuestion
    answer: str
    evaluation: AnswerEvaluation


# Shared state of the LangGraph workflow
class InterviewState(TypedDict):

    # Interview configuration
    role: str
    topic: str
    difficulty: Literal["Easy", "Medium", "Hard"]
    total_questions: int

    # Current interview progress
    question_count: int
    current_question: Optional[InterviewQuestion]
    current_answer: str
    current_evaluation: Optional[AnswerEvaluation]

    # Interview memory
    history: List[InterviewRecord]

    # Adaptive interview control
    follow_up_required: bool
    interview_completed: bool

    # Final results
    overall_score: float
    final_report: Optional[InterviewReport]


# Initialize a new interview session
def initialize_state(
    role: str,
    topic: str,
    difficulty: Literal["Easy", "Medium", "Hard"],
    total_questions: int
) -> InterviewState:

    if total_questions <= 0:
        raise ValueError("Total questions must be positive")

    return {
        "role": role,
        "topic": topic,
        "difficulty": difficulty,
        "total_questions": total_questions,

        "question_count": 0,
        "current_question": None,
        "current_answer": "",
        "current_evaluation": None,

        "history": [],

        "follow_up_required": False,
        "interview_completed": False,

        "overall_score": 0.0,
        "final_report": None
    }