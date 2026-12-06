from backend.llm import llm
from backend.schemas import InterviewQuestion


structured_llm = llm.with_structured_output(
    InterviewQuestion
)

response = structured_llm.invoke(
    """
    Generate one technical interview question
    for an AI Engineer.

    Topic: Natural Language Processing
    Difficulty: Medium
    """
)

print(response.model_dump_json(indent=4))