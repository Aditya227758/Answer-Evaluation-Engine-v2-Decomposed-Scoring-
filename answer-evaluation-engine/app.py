from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from models import EvaluationRequest, EvaluationResponse
from concept_extractor import ConceptExtractor
from scorer import Scorer
from feedback import FeedbackEngine

app = FastAPI(title="Answer Evaluation Engine")

# Setup templates directory
templates = Jinja2Templates(directory="templates")

@app.get("/ui", response_class=HTMLResponse)
def get_ui(request: Request):
    """Renders the single-page application UI."""
    return templates.TemplateResponse(request=request, name="index.html")

@app.post("/evaluate", response_model=EvaluationResponse)
def evaluate_answer(payload: EvaluationRequest):
    """API Endpoint that evaluates input questions and answers."""
    # 1. Extract concepts
    concepts = ConceptExtractor.extract_concepts(payload.question)
    
    # 2. Score concepts individually
    concept_scores = Scorer.score_concepts(payload.answer, concepts)
    
    # 3. Calculate total aggregate score
    total_score = Scorer.calculate_total_score(concept_scores)
    
    # 4. Generate explainable feedback strings
    feedback = FeedbackEngine.generate_feedback(concept_scores)
    
    return EvaluationResponse(
        total_score=total_score,
        concept_scores=concept_scores,
        feedback=feedback
    )