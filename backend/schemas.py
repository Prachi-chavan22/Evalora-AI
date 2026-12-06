from pydantic import BaseModel, Field
from typing import Literal, List


# Schema for interview question generation
class InterviewQuestion(BaseModel):

    question: str = Field(
        description="Technical interview question"
    )

    topic: str = Field(
        description="Topic of the interview question"
    )

    difficulty: Literal["Easy", "Medium", "Hard"] = Field(
        description="Difficulty level of the question"
    )

    expected_answer: str = Field(
        description="Expected answer for internal evaluation"
    )


# Schema for candidate answer evaluation
class AnswerEvaluation(BaseModel):

    correctness: int = Field(
        ge=0, le=10,
        description="Technical correctness score"
    )

    relevance: int = Field(
        ge=0, le=10,
        description="Relevance of the candidate answer"
    )

    clarity: int = Field(
        ge=0, le=10,
        description="Clarity of explanation"
    )

    technical_depth: int = Field(
        ge=0, le=10,
        description="Depth of technical understanding"
    )

    feedback: str = Field(
        description="Detailed feedback on the answer"
    )

    strengths: List[str] = Field(
        description="Strengths of the candidate answer"
    )

    weaknesses: List[str] = Field(
        description="Weaknesses of the candidate answer"
    )

    improvement_suggestions: List[str] = Field(
        description="Suggestions to improve the answer"
    )

    follow_up_required: bool = Field(
        description="Whether a follow-up question is needed"
    )

    @property
    def overall_score(self) -> float:
        return round(
            (
                self.correctness
                + self.relevance
                + self.clarity
                + self.technical_depth
            ) / 4,
            2
        )


# Schema for final interview report
class InterviewReport(BaseModel):

    performance_summary: str = Field(
        description="Summary of overall interview performance"
    )

    strengths: List[str] = Field(
        description="Overall candidate strengths"
    )

    weaknesses: List[str] = Field(
        description="Areas requiring improvement"
    )

    recommended_topics: List[str] = Field(
        description="Topics the candidate should study"
    )

    final_feedback: str = Field(
        description="Final personalized interview feedback"
    )