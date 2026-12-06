from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt
from langgraph.checkpoint.serde.jsonplus import JsonPlusSerializer

from backend.state import InterviewState

from backend.nodes import (
    generate_question,
    evaluate_answer,
    adaptive_decision,
    generate_report
)

def receive_answer(state: InterviewState) -> dict:

    question = state["current_question"]

    if question is None:
        raise ValueError("No question available")

    answer = interrupt({
        "question_number": state["question_count"] + 1,
        "question": question.question,
        "topic": question.topic,
        "difficulty": question.difficulty
    })

    if not isinstance(answer, str) or not answer.strip():
        raise ValueError("Candidate answer cannot be empty")

    return {
        "current_answer": answer.strip()
    }

def route_interview(state: InterviewState) -> str:

    if state["interview_completed"]:
        return "report"

    return "continue"

def build_graph():

    workflow = StateGraph(InterviewState)

    # Register nodes
    workflow.add_node(
        "generate_question", generate_question
    )

    workflow.add_node(
        "receive_answer", receive_answer
    )

    workflow.add_node(
        "evaluate_answer", evaluate_answer
    )

    workflow.add_node(
        "adaptive_decision", adaptive_decision
    )

    workflow.add_node(
        "generate_report", generate_report
    )

    # Define edges
    workflow.add_edge(START, "generate_question")

    workflow.add_edge(
        "generate_question", "receive_answer"
    )

    workflow.add_edge(
        "receive_answer", "evaluate_answer"
    )

    workflow.add_edge(
        "evaluate_answer", "adaptive_decision"
    )

    # Conditional routing
    workflow.add_conditional_edges(
        "adaptive_decision",
        route_interview,
        {
            "continue": "generate_question",
            "report": "generate_report"
        }
    )

    workflow.add_edge("generate_report", END)

    # Enable checkpointing
    serializer = JsonPlusSerializer(
    allowed_msgpack_modules=[
        ("backend.schemas", "InterviewQuestion"),
        ("backend.schemas", "AnswerEvaluation"),
        ("backend.schemas", "InterviewReport")
        ]
    )

    memory = InMemorySaver(serde=serializer)

    # Compile the graph
    return workflow.compile(checkpointer=memory)


interview_graph = build_graph()

