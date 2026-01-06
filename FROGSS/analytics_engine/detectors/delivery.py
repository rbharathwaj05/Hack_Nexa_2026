# analytics_engine/detectors/delivery.py
"""
Delivery anomaly detection.
Monitors for SLA breaches and delivery delays.
"""

from datetime import datetime, timedelta
from typing import Dict, Any, Optional, List
from analytics_engine.schemas import build_event


def detect_sla_breach(business_state: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Detect if customer SLA has been breached.
    Returns event if sla_status is BREACHED.
    """
    sla_status = business_state.get("customer_sla_status", "")
    
    if sla_status == "BREACHED":
        return build_event(
            event_type="DELIVERY_ISSUE",
            severity="CRITICAL",
            description="Customer SLA has been breached. Immediate action required.",
            confidence=0.99,
            context={"sla_status": sla_status}
        )
    return None


def detect_delivery_delay(active_orders: int) -> Optional[Dict[str, Any]]:
    """
    Detect if there are delivery delays based on order volume.
    """
    if active_orders > 100:
        return build_event(
            event_type="DELIVERY_ISSUE",
            severity="HIGH",
            description=f"High order volume ({active_orders}) may cause delivery delays.",
            confidence=0.75,
            context={"active_orders": active_orders}
        )
    return None


def detect_delivery_anomalies(business_state: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Detect all delivery anomalies.
    Returns list of events.
    """
    events = []
    
    # Check SLA breach
    sla_event = detect_sla_breach(business_state)
    if sla_event:
        events.append(sla_event)
    
    # Check delivery delays
    active_orders = business_state.get("active_orders", 0)
    delay_event = detect_delivery_delay(active_orders)
    if delay_event:
        events.append(delay_event)
    
    return events
