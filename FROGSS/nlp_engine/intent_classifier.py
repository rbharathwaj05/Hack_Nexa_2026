# nlp_engine/intent_classifier.py
"""
Intent classification for customer messages.
Maps user input to predefined intents.
"""

from typing import List, Tuple

# Supported intents
INTENTS = {
    "TRACK_ORDER",
    "DELIVERY_ISSUE",
    "REFUND_REQUEST",
    "PRODUCT_INFO",
    "COMPLAINT",
    "GENERAL_INQUIRY",
    "UNKNOWN"
}

# Intent patterns (priority ordered)
INTENT_PATTERNS = {
    "REFUND_REQUEST": [
        "refund", "return", "cancel", "money back", "reimburse",
        "get money back", "want my money"
    ],
    "DELIVERY_ISSUE": [
        "late", "delay", "delayed", "not arrived", "where is",
        "location", "stuck", "lost", "missing", "tracking"
    ],
    "TRACK_ORDER": [
        "track", "where", "status", "progress", "shipped",
        "delivery date", "order number", "tracking number"
    ],
    "COMPLAINT": [
        "complaint", "bad", "poor", "issue", "problem", "broken",
        "damaged", "defective", "unhappy", "dissatisfied", "disappointed"
    ],
    "PRODUCT_INFO": [
        "product", "specs", "features", "price", "cost", "availability",
        "stock", "details", "info", "information", "about"
    ],
    "GENERAL_INQUIRY": [
        "help", "support", "hello", "hi", "hey", "question",
        "ask", "contact", "account", "profile"
    ]
}


def classify_intent(message: str) -> str:
    """
    Classify customer message into one of the supported intents.
    Uses keyword matching with priority ordering.
    
    Returns: Intent name (string)
    """
    if not message or not isinstance(message, str):
        return "UNKNOWN"
    
    msg = message.lower().strip()
    
    # Check each intent in priority order
    for intent, keywords in INTENT_PATTERNS.items():
        for keyword in keywords:
            if keyword in msg:
                return intent
    
    return "UNKNOWN"


def get_intent_confidence(message: str, intent: str) -> float:
    """
    Compute confidence score for intent classification.
    Higher confidence if multiple keywords match.
    """
    if intent == "UNKNOWN":
        return 0.3
    
    msg = message.lower().strip()
    keywords = INTENT_PATTERNS.get(intent, [])
    
    matches = 0
    for keyword in keywords:
        if keyword in msg:
            matches += 1
    
    # Confidence = proportion of keywords matched, max 0.99
    if not keywords:
        return 0.5
    
    confidence = min(0.99, (matches / len(keywords)) * 0.5 + 0.5)
    return round(confidence, 2)
