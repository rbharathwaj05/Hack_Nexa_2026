# agentic_core/agent/rules.py
"""
Priority-ordered deterministic decision rules.
Each rule checks conditions and returns (action, reason) or None.
Rules are checked in order - first match wins.
"""

from typing import Callable, Optional, Tuple


def rule_sla_breach(input_data: dict) -> Optional[Tuple[str, str]]:
    """
    PRIORITY 1: SLA Breach
    If customer SLA status is "BREACHED", escalate immediately.
    """
    business = input_data.get("business_state", {})
    sla_status = business.get("customer_sla_status", "")
    
    if sla_status == "BREACHED":
        return (
            "ESCALATE_TO_SUPPORT",
            "Customer SLA has been breached. Immediate escalation required."
        )
    
    return None


def rule_revenue_anomaly(input_data: dict) -> Optional[Tuple[str, str]]:
    """
    PRIORITY 2: Revenue Anomaly
    If total_revenue anomaly detected in analytics, notify admin.
    """
    analytics = input_data.get("analytics_events", [])
    
    for event in analytics:
        if event.get("event_type") == "REVENUE_ANOMALY":
            severity = event.get("severity", "")
            if severity in ["HIGH", "CRITICAL"]:
                return (
                    "NOTIFY_ADMIN",
                    f"Revenue anomaly detected: {event.get('description', 'Unknown')}"
                )
    
    return None


def rule_product_anomaly(input_data: dict) -> Optional[Tuple[str, str]]:
    """
    PRIORITY 3: Product Surge/Drop
    If inventory anomaly detected, notify for restock or alert.
    """
    analytics = input_data.get("analytics_events", [])
    
    for event in analytics:
        if event.get("event_type") == "PRODUCT_ANOMALY":
            description = event.get("description", "")
            if "restock" in description.lower():
                return (
                    "RESTOCK_PRODUCT",
                    f"Product inventory issue: {description}"
                )
            else:
                return (
                    "SEND_ALERT",
                    f"Product anomaly detected: {description}"
                )
    
    return None


def rule_delivery_issue(input_data: dict) -> Optional[Tuple[str, str]]:
    """
    PRIORITY 4: Delivery Issues
    If delivery anomaly detected, notify customer and/or escalate.
    """
    analytics = input_data.get("analytics_events", [])
    
    for event in analytics:
        if event.get("event_type") == "DELIVERY_ISSUE":
            severity = event.get("severity", "")
            if severity in ["CRITICAL", "HIGH"]:
                return (
                    "ESCALATE_TO_SUPPORT",
                    f"Delivery issue detected: {event.get('description', 'Unknown')}"
                )
            else:
                return (
                    "NOTIFY_CUSTOMER",
                    f"Delivery update: {event.get('description', 'Unknown')}"
                )
    
    return None


def rule_complaint_detection(input_data: dict) -> Optional[Tuple[str, str]]:
    """
    PRIORITY 5: Complaint Detection
    If NLP intent is COMPLAINT, log and escalate.
    """
    nlp = input_data.get("nlp", {})
    intent = nlp.get("intent", "")
    
    if intent == "COMPLAINT":
        return (
            "LOG_COMPLAINT",
            "Customer complaint detected. Logged for resolution."
        )
    
    return None


def rule_refund_request(input_data: dict) -> Optional[Tuple[str, str]]:
    """
    PRIORITY 6: Refund Request
    If NLP intent is REFUND_REQUEST, initiate refund process.
    """
    nlp = input_data.get("nlp", {})
    intent = nlp.get("intent", "")
    
    if intent == "REFUND_REQUEST":
        entities = nlp.get("entities", {})
        order_id = entities.get("order_id", "unknown")
        return (
            "REFUND_ORDER",
            f"Refund requested for order {order_id}."
        )
    
    return None


def rule_track_order(input_data: dict) -> Optional[Tuple[str, str]]:
    """
    PRIORITY 7: Track Order
    If NLP intent is TRACK_ORDER, respond with tracking info.
    """
    nlp = input_data.get("nlp", {})
    intent = nlp.get("intent", "")
    
    if intent == "TRACK_ORDER":
        entities = nlp.get("entities", {})
        order_id = entities.get("order_id", "unknown")
        return (
            "TRACK_ORDER",
            f"Retrieving tracking information for order {order_id}."
        )
    
    return None


def rule_delivery_issue_intent(input_data: dict) -> Optional[Tuple[str, str]]:
    """
    PRIORITY 8: Delivery Issue Intent
    If NLP intent is DELIVERY_ISSUE, escalate or notify.
    """
    nlp = input_data.get("nlp", {})
    intent = nlp.get("intent", "")
    
    if intent == "DELIVERY_ISSUE":
        return (
            "ESCALATE_TO_SUPPORT",
            "Delivery issue reported by customer. Escalating to support."
        )
    
    return None


def rule_product_inquiry(input_data: dict) -> Optional[Tuple[str, str]]:
    """
    PRIORITY 9: Product Information Request
    If NLP intent is PRODUCT_INFO, respond with product details.
    """
    nlp = input_data.get("nlp", {})
    intent = nlp.get("intent", "")
    
    if intent == "PRODUCT_INFO":
        entities = nlp.get("entities", {})
        product_name = entities.get("product_name", "requested product")
        return (
            "NOTIFY_CUSTOMER",
            f"Providing information for {product_name}."
        )
    
    return None


def rule_low_confidence(input_data: dict) -> Optional[Tuple[str, str]]:
    """
    PRIORITY 10: Low Confidence Fallback
    If NLP confidence is very low, escalate or no-op.
    """
    nlp = input_data.get("nlp", {})
    confidence = nlp.get("confidence", 1.0)
    
    if confidence < 0.3:
        return (
            "ESCALATE_TO_SUPPORT",
            "Low confidence in understanding customer intent. Escalating to human support."
        )
    
    return None


# Priority-ordered rule list
# Rules are evaluated in this order - first match wins
RULES_BY_PRIORITY: list = [
    rule_sla_breach,
    rule_revenue_anomaly,
    rule_product_anomaly,
    rule_delivery_issue,
    rule_complaint_detection,
    rule_refund_request,
    rule_track_order,
    rule_delivery_issue_intent,
    rule_product_inquiry,
    rule_low_confidence,
]
