# nlp_engine/nlp_engine.py
"""
Main NLP engine.
Orchestrates intent classification, entity extraction, and confidence scoring.
"""

from typing import Dict, Any
from .intent_classifier import classify_intent, get_intent_confidence
from .entity_extractor import extract_entities
from .confidence import compute_confidence

import sys
import os

# Try to import ML classifier for enrichment
ML_AVAILABLE = False
try:
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
    from backend.ml.product_classifier import get_classifier
    ML_AVAILABLE = True
except:
    ML_AVAILABLE = False


def process_message(message: str) -> Dict[str, Any]:
    """
    Full NLP processing pipeline.
    
    Input: Customer message (string)
    Output: {
        "intent": str,
        "confidence": float,
        "entities": dict,
        "text": str
    }
    """
    
    if not message or not isinstance(message, str):
        return {
            "intent": "UNKNOWN",
            "confidence": 0.0,
            "entities": {},
            "text": ""
        }
    
    # Step 1: Intent classification
    intent = classify_intent(message)
    
    # Step 2: Entity extraction
    entities = extract_entities(message)
    
    # Step 3: Confidence scoring
    confidence = compute_confidence(intent, entities)
    
    # Step 4: ML enrichment (optional)
    if ML_AVAILABLE and intent == "PRODUCT_INFO":
        try:
            classifier = get_classifier()
            if classifier and hasattr(classifier, 'predict_category'):
                prediction = classifier.predict_category(message)
                if prediction:
                    if prediction.get("confidence", 0) > 0.6:
                        entities["product_category"] = prediction.get("category")
        except:
            pass  # Silently fail if ML not available
    
    return {
        "intent": intent,
        "confidence": confidence,
        "entities": entities,
        "text": message.strip()
    }

