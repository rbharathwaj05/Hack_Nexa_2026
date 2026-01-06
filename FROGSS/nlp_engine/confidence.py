# nlp_engine/confidence.py
"""
Confidence score computation for NLP results.
Higher confidence = more certain about intent and entities.
"""

from typing import Dict, Any


def compute_confidence(intent: str, entities: Dict[str, Any]) -> float:
    """
    Compute overall confidence score for NLP processing.
    
    Factors:
    - Intent classification confidence
    - Entity extraction completeness
    - Message clarity
    
    Returns: float between 0.0 and 1.0
    """
    
    # Base confidence by intent
    base_confidence = {
        "TRACK_ORDER": 0.85,
        "DELIVERY_ISSUE": 0.80,
        "REFUND_REQUEST": 0.90,
        "PRODUCT_INFO": 0.75,
        "COMPLAINT": 0.85,
        "GENERAL_INQUIRY": 0.70,
        "UNKNOWN": 0.30
    }
    
    confidence = base_confidence.get(intent, 0.5)
    
    # Boost confidence if entities present
    if entities:
        entity_boost = min(0.1, len(entities) * 0.05)
        confidence = min(0.99, confidence + entity_boost)
    
    # Required entities by intent
    required_entities = {
        "TRACK_ORDER": ["order_id"],
        "REFUND_REQUEST": ["order_id"],
        "PRODUCT_INFO": ["product_name"],
        "DELIVERY_ISSUE": ["order_id"],
    }
    
    # Reduce confidence if required entities missing
    required = required_entities.get(intent, [])
    for entity in required:
        if entity not in entities:
            confidence *= 0.85  # 15% reduction for missing entity
    
    # Final confidence should not exceed 0.99 or go below 0.0
    return round(max(0.0, min(0.99, confidence)), 2)
