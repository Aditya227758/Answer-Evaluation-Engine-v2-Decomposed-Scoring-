from typing import List

class ConceptExtractor:
    @staticmethod
    def extract_concepts(question: str) -> List[str]:
        """
        Extracts key concepts from the question text.
        For demo purposes, it dynamically falls back to standard key phrases if not matched.
        """
        q_lower = question.lower()
        if "machine learning" in q_lower:
            return ["Machine Learning Definition", "Types of Machine Learning"]
        elif "database" in q_lower or "sql" in q_lower:
            return ["Database Management", "SQL Querying"]
        
        # Generic fallback if an arbitrary question is entered
        return ["Core Subject Understanding", "Contextual Completeness"]