# analytics_engine/aggregates.py
"""
Analytics aggregation functions.
Combines detector outputs and produces summary signals.
"""

from typing import Dict, Any, List
from .detectors import delivery, revenue, product, customer


def aggregate_analytics_events(business_state: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Run all detectors and aggregate their outputs.
    Returns list of all analytics events.
    """
    events = []
    
    # Run delivery detector
    delivery_events = delivery.detect_delivery_anomalies(business_state)
    events.extend(delivery_events)
    
    # Run revenue detector
    revenue_events = revenue.detect_revenue_anomalies(business_state)
    events.extend(revenue_events)
    
    # Run product detector
    product_events = product.detect_product_anomalies(business_state)
    events.extend(product_events)
    
    # Run customer detector
    customer_events = customer.detect_customer_anomalies(business_state)
    events.extend(customer_events)
    
    return events


def build_analytics_summary(business_state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Build a summary of all analytics data.
    """
    events = aggregate_analytics_events(business_state)
    
    summary = {
        "total_events": len(events),
        "critical_events": len([e for e in events if e.get("severity") == "CRITICAL"]),
        "high_events": len([e for e in events if e.get("severity") == "HIGH"]),
        "medium_events": len([e for e in events if e.get("severity") == "MEDIUM"]),
        "low_events": len([e for e in events if e.get("severity") == "LOW"]),
        "events": events,
        "business_metrics": {
            "active_orders": business_state.get("active_orders", 0),
            "total_revenue": business_state.get("total_revenue", 0.0),
            "sla_status": business_state.get("customer_sla_status", "UNKNOWN"),
            "inventory_items": len(business_state.get("product_inventory", {})),
            "complaint_count": len(business_state.get("recent_complaints", []))
        }
    }
    
    return summary


def normalize_signals(events: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Normalize analytics signals for agent consumption.
    """
    normalized = []
    
    for event in events:
        normalized_event = {
            "event_type": event.get("event_type", "UNKNOWN"),
            "severity": event.get("severity", "MEDIUM"),
            "description": event.get("description", ""),
            "confidence": event.get("confidence", 0.5),
            "timestamp": event.get("timestamp", ""),
            "context": event.get("context", {})
        }
        normalized.append(normalized_event)
    
    return normalized
