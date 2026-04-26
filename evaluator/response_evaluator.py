import re
from typing import Any, Dict, List

class ResponseEvaluator:
    """
    Evaluates LLM responses based on keyword matching and semantic alignment placeholders.
    """

    @staticmethod
    def evaluate_response(response: Any, expected_data: Dict[str, Any]) -> float:
        """
        Calculates a score based on keywords and basic semantic checks.
        """
        # Defensive Check: Ensure response is a string
        clean_response: str = ""
        if not isinstance(response, str):
            if isinstance(response, (list, tuple)) and len(response) > 0:
                clean_response = str(response[0])
            else:
                clean_response = str(response)
        else:
            clean_response = response

        if not clean_response.strip():
            return 0.0

        keywords: List[str] = expected_data.get("keywords", [])
        if not keywords:
            return 1.0 # Default to pass if no keywords are defined

        matched_keywords: int = 0
        response_lower: str = clean_response.lower()

        for kw in keywords:
            # Simple keyword matching using regex for better boundary detection
            if re.search(rf"\b{re.escape(kw.lower())}\b", response_lower):
                matched_keywords += 1

        keyword_score: float = matched_keywords / len(keywords)
        
        # Placeholder for Semantic Relevance logic
        semantic_score: float = 1.0 if len(clean_response) > 10 else 0.5 

        # Final weighted score
        final_score: float = (keyword_score * 0.7) + (semantic_score * 0.3)
        return float(round(final_score, 2))
