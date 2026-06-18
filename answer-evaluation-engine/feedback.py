from typing import List
from models import ConceptScore

class FeedbackEngine:
    @staticmethod
    def generate_feedback(concept_scores: List[ConceptScore]) -> str:
        """Generates dynamic breakdown feedback based on concept performance."""
        good_concepts = [c.concept for c in concept_scores if c.score >= 7]
        partial_concepts = [c.concept for c in concept_scores if 4 <= c.score < 7]
        poor_concepts = [c.concept for c in concept_scores if c.score < 4]
        
        feedback_pieces = []
        if good_concepts:
            feedback_pieces.append(f"Strong understanding demonstrated in: {', '.join(good_concepts)}.")
        if partial_concepts:
            feedback_pieces.append(f"Partially covered concepts needing expansion: {', '.join(partial_concepts)}.")
        if poor_concepts:
            feedback_pieces.append(f"Missing or weak details on: {', '.join(poor_concepts)}.")
            
        if not feedback_pieces:
            return "Answer received. Evaluation complete."
            
        return " ".join(feedback_pieces)