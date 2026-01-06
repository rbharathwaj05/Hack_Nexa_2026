# analytics_engine/detectors/revenue.py
"""
Revenue anomaly detection.
Monitors for revenue spikes, drops, and anomalies.
"""

from typing import Dict, Any, Optional, List
from analytics_engine.schemas import build_event


# Historical revenue baseline for anomaly detection
BASELINE_REVENUE = 5000.0  # Expected daily revenue
ANOMALY_THRESHOLD = 0.3    # 30% deviation is anomaly


def detect_revenue_drop(total_revenue: float) -> Optional[Dict[str, Any]]:
    """
    Detect revenue drops below baseline.
    """
    if total_revenue < BASELINE_REVENUE * (1 - ANOMALY_THRESHOLD):
        drop_percentage = ((BASELINE_REVENUE - total_revenue) / BASELINE_REVENUE) * 100
        return build_event(
            event_type="REVENUE_ANOMALY",
            severity="HIGH",
            description=f"Revenue drop detected: {drop_percentage:.1f}% below baseline.",
            confidence=0.85,
            context={
                "total_revenue": total_revenue,
                "baseline_revenue": BASELINE_REVENUE,
                "drop_percentage": drop_percentage
            }
        )
    return None


def detect_revenue_spike(total_revenue: float) -> Optional[Dict[str, Any]]:
    """
    Detect revenue spikes above baseline.
    """
    if total_revenue > BASELINE_REVENUE * (1 + ANOMALY_THRESHOLD):
        spike_percentage = ((total_revenue - BASELINE_REVENUE) / BASELINE_REVENUE) * 100
        return build_event(
            event_type="REVENUE_ANOMALY",
            severity="MEDIUM",
            description=f"Revenue spike detected: {spike_percentage:.1f}% above baseline.",
            confidence=0.80,
            context={
                "total_revenue": total_revenue,
                "baseline_revenue": BASELINE_REVENUE,
                "spike_percentage": spike_percentage
            }
        )
    return None


def detect_revenue_anomalies(business_state: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Detect all revenue anomalies.
    Returns list of events.
    """
    events = []
    total_revenue = business_state.get("total_revenue", 0.0)
    
    # Check revenue drop
    drop_event = detect_revenue_drop(total_revenue)
    if drop_event:
        events.append(drop_event)
        return events  # Return drop event only, not spike
    
    # Check revenue spike
    spike_event = detect_revenue_spike(total_revenue)
    if spike_event:
        events.append(spike_event)
    
    return events
