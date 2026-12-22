from typing import Any, List, Literal, Optional, Union

from pydantic import BaseModel, Field

ExerciseType = Literal["mcq", "short_answer", "code"]


class ExerciseListItem(BaseModel):
    id: int
    exercise_type: ExerciseType
    prompt: str
    choices: Optional[List[str]] = None
    difficulty: str


class ExerciseSubmitRequest(BaseModel):
    answer: Union[str, int, List[str]]


class ExerciseSubmitResponse(BaseModel):
    exercise_id: int
    is_correct: bool
    explanation: Optional[str] = None
    correct_answer: Optional[Any] = None
