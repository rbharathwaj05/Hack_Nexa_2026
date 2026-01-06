# analytics_engine/detectors/customer.py
"""
Customer anomaly detection.
Monitors for complaints, refunds, and customer satisfaction issues.
"""

from typing import Dict, Any, Optional, List
from analytics_engine.schemas import build_event


# Thresholds
COMPLAINT_THRESHOLD = 3  # If more than 3 complaints, escalate


def detect_complaints(recent_complaints: List[str]) -> Optional[Dict[str, Any]]:
    """
    Detect if customer has multiple complaints.
    """
    complaint_count = len(recent_complaints)
    
    if complaint_count >= COMPLAINT_THRESHOLD:
        return build_event(
            event_type="CUSTOMER_ISSUE",
            severity="HIGH",
            description=f"Customer has {complaint_count} recent complaints. Requires intervention.",
            confidence=0.95,
            context={
                "complaint_count": complaint_count,
                "complaints": recent_complaints,
                "action": "escalate"
            }
        )
    elif complaint_count > 0:
        return build_event(
            event_type="CUSTOMER_ISSUE",
            severity="MEDIUM",
            description=f"Customer has {complaint_count} complaint(s). Monitor.",
            confidence=0.85,
            context={
                "complaint_count": complaint_count,
                "complaints": recent_complaints,
                "action": "monitor"
            }
        )
    
    return None


def detect_customer_anomalies(business_state: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Detect all customer anomalies.
    Returns list of events.
    """
    events = []
    recent_complaints = business_state.get("recent_complaints", [])
    
    # Check complaints
    complaint_event = detect_complaints(recent_complaints)
    if complaint_event:
        events.append(complaint_event)
    
    return events
