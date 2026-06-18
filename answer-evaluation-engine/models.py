from pydantic import BaseModel
from typing import List

class EvaluationRequest(BaseModel):
    question: str
    answer: str

class ConceptScore(BaseModel):
    concept: str
    score: int

class EvaluationResponse(BaseModel):
    total_score: int
    concept_scores: List[ConceptScore]
    feedback: str