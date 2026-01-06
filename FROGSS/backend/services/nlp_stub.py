# backend/services/nlp_stub.py

def analyze_text(text: str) -> dict:
    text_lower = text.lower()

    # Intent detection (rule-based stub)
    if "order" in text_lower:
        intent = "TRACK_ORDER"
    elif "refund" in text_lower:
        intent = "REQUEST_REFUND"
    elif "delay" in text_lower:
        intent = "DELIVERY_ISSUE"
    else:
        intent = "UNKNOWN"

    # Entity extraction (very controlled)
    entities = {}
    words = text_lower.split()

    for word in words:
        if word.isdigit():
            entities["order_id"] = word
            break

    # Confidence (stubbed but realistic)
    confidence = 0.9 if intent != "UNKNOWN" else 0.4

    return {
        "intent": intent,
        "entities": entities,
        "confidence": confidence
    }


def build_response(nlp_result: dict) -> dict:
    """
    Stub response builder for Agent Core.
    Returns a simple default structure that matches expected API output.
    """
    intent = nlp_result.get("intent", "UNKNOWN")

    if intent == "TRACK_ORDER":
        message = "Tracking your order..."
        action = "TRACK_ORDER_ACTION"
    elif intent == "REQUEST_REFUND":
        message = "Processing your refund request..."
        action = "REFUND_ACTION"
    elif intent == "DELIVERY_ISSUE":
        message = "We are checking your delivery issue..."
        action = "DELIVERY_CHECK_ACTION"
    else:
        message = "No action required"
        action = "NO_OP"

    return {
        "decision": {"action": action, "reason": "Stub logic applied"},
        "result": {"message": message}
    }
