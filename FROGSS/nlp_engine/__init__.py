# nlp_engine/__init__.py
"""
NLP Engine Module
Intent classification, entity extraction, and confidence scoring.
"""

__version__ = "1.0.0"
__all__ = ["nlp_engine", "intent_classifier", "entity_extractor", "confidence"]

from nlp_engine.nlp_engine import process_message
from nlp_engine.intent_classifier import classify_intent
from nlp_engine.entity_extractor import extract_entities
from nlp_engine.confidence import compute_confidence
