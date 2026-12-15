
from pydantic import BaseModel, Field, ConfigDict
from typing import Literal

class AnswerRequest(BaseModel):
    model_config = ConfigDict(extra='forbid')
    question: str = Field(
        min_length=1,
        max_length=2000,
        default="What is snow?"
    )
    context: str | None = Field(
        default="I am five",
        min_length=1,
        max_length=2000
    )

class AnswerResponse(BaseModel):
    answer: str | None
    status: Literal["answered", "needs_context"]
    references: list[str]

class StructuredRequest(AnswerRequest):
    format: Literal["bullets", "question_list"] = "bullets"

class StructuredResponse(AnswerResponse):
    format: Literal["bullets", "question_list"]

class AnswerRequestV2(AnswerRequest):
    question: str = Field(
        min_lenght=1,
        max_length=600,
        default="What is snow?"
    )
   