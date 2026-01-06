# analytics_engine/events.py
"""
Event stream management.
Maintains in-memory event log for analytics and dashboard.
"""

from typing import List, Dict, Any
from collections import deque
from datetime import datetime, timedelta

# In-memory event stream (limited to last 1000 events)
EVENT_STREAM: deque = deque(maxlen=1000)

# Event history for alerting
ACTIVE_ALERTS: Dict[str, Any] = {}


def emit_event(event: Dict[str, Any]) -> None:
    """
    Emit an analytics event to the stream.
    """
    event_with_timestamp = {
        **event,
        "timestamp": event.get("timestamp", datetime.utcnow().isoformat()),
        "event_id": len(EVENT_STREAM) + 1
    }
    EVENT_STREAM.append(event_with_timestamp)
    
    # Create alert if critical
    if event.get("severity") == "CRITICAL":
        create_alert(event_with_timestamp)


def get_events(limit: int = None) -> List[Dict[str, Any]]:
    """
    Get recent events from the stream.
    """
    if limit is None:
        return list(EVENT_STREAM)
    return list(EVENT_STREAM)[-limit:]


def get_recent_events(minutes: int = 30) -> List[Dict[str, Any]]:
    """
    Get events from the last N minutes.
    """
    cutoff = datetime.utcnow() - timedelta(minutes=minutes)
    recent = []
    
    for event in EVENT_STREAM:
        try:
            event_time = datetime.fromisoformat(event.get("timestamp", ""))
            if event_time > cutoff:
                recent.append(event)
        except:
            pass
    
    return recent


def clear_events() -> None:
    """
    Clear the event stream (use carefully).
    """
    EVENT_STREAM.clear()


def create_alert(event: Dict[str, Any]) -> None:
    """
    Create an active alert for critical events.
    """
    alert_key = f"{event.get('event_type')}_{event.get('timestamp')}"
    ACTIVE_ALERTS[alert_key] = {
        "event": event,
        "created_at": datetime.utcnow().isoformat(),
        "acknowledged": False
    }


def get_active_alerts() -> List[Dict[str, Any]]:
    """
    Get all active alerts.
    """
    return list(ACTIVE_ALERTS.values())


def acknowledge_alert(alert_key: str) -> bool:
    """
    Acknowledge an alert.
    """
    if alert_key in ACTIVE_ALERTS:
        ACTIVE_ALERTS[alert_key]["acknowledged"] = True
        return True
    return False


def clear_alerts() -> None:
    """
    Clear all alerts.
    """
    ACTIVE_ALERTS.clear()
