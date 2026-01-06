# backend/services/analytics_stub.py

from typing import List, Dict
from datetime import datetime
import random

# ========================================
# Global Alert & Action Tracking
# ========================================
ALERTS: List[Dict] = []
ACTION_LOG: List[Dict] = []
DELIVERY_STATS: Dict = {
    "delayed_orders": 0,
    "revenue_today": 0.0,
    "top_product": "Product A",
}

# ========================================
# Notification & Alert Functions
# ========================================

def notify_business(reason: str) -> Dict:
    """
    Triggers business notification.
    Can be escalated, delayed, or sent immediately.
    """
    alert = {
        "timestamp": datetime.now().isoformat(),
        "type": "notification",
        "title": "⚠️ System Alert",
        "message": reason,
        "severity": "high"
    }
    ALERTS.append(alert)
    print(f"[ALERT] Business notified: {reason}")
    return alert


def log_agent_action(action: str, reason: str, status: str = "executed") -> Dict:
    """
    Logs all agent actions for business audit trail.
    """
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "action": action,
        "reason": reason,
        "status": status
    }
    ACTION_LOG.append(log_entry)
    print(f"[ACTION LOG] {action}: {reason} ({status})")
    return log_entry


def detect_anomalies() -> List[Dict]:
    """
    Proactively detects anomalies and generates alerts.
    Can be called by scheduler for autonomous triggering.
    """
    anomalies = []

    # Simulate detecting delivery delays
    delayed_count = random.randint(0, 5)
    if delayed_count > 0:
        anomaly = {
            "timestamp": datetime.now().isoformat(),
            "type": "anomaly",
            "title": f"🚚 {delayed_count} Delayed Deliveries Detected",
            "message": f"Found {delayed_count} orders exceeding SLA thresholds.",
            "severity": "critical",
            "action_required": True
        }
        anomalies.append(anomaly)
        ALERTS.append(anomaly)

    # Simulate detecting unusual sales patterns
    if random.random() > 0.7:
        anomaly = {
            "timestamp": datetime.now().isoformat(),
            "type": "anomaly",
            "title": "📈 Unusual Sales Pattern Detected",
            "message": "Detected 40% increase in order volume compared to average.",
            "severity": "warning",
            "action_required": False
        }
        anomalies.append(anomaly)
        ALERTS.append(anomaly)

    # Simulate detecting refund spike
    if random.random() > 0.8:
        anomaly = {
            "timestamp": datetime.now().isoformat(),
            "type": "anomaly",
            "title": "💰 Refund Rate Spike Detected",
            "message": "Refund requests increased by 25% in the last hour.",
            "severity": "warning",
            "action_required": True
        }
        anomalies.append(anomaly)
        ALERTS.append(anomaly)

    # Proactive notification
    if anomalies:
        for anomaly in anomalies:
            if anomaly.get("action_required"):
                notify_business(anomaly["message"])

    return anomalies


def get_analytics_summary() -> Dict:
    """
    Returns comprehensive analytics summary.
    Used for business dashboard.
    """
    return {
        "delayed_orders": random.randint(1, 10),
        "revenue_today": round(random.uniform(1000, 50000), 2),
        "top_product": random.choice(["Laptop", "Phone", "Tablet", "Headphones", "Watch"]),
        "alert_count": len(ALERTS),
        "action_count": len(ACTION_LOG),
        "timestamp": datetime.now().isoformat()
    }


def trigger_autonomous_action(trigger_type: str) -> Dict:
    """
    Triggers autonomous agent actions without human intervention.
    Called by scheduler for proactive notifications.
    """
    actions = {
        "HIGH_DELAY": {
            "action": "NOTIFY",
            "reason": "Order SLA threshold exceeded. Proactive customer notification triggered."
        },
        "LOW_INVENTORY": {
            "action": "NOTIFY",
            "reason": "Inventory level critical. Automatic reorder trigger initiated."
        },
        "UNUSUAL_REFUND_RATE": {
            "action": "ESCALATE",
            "reason": "Refund rate anomaly detected. Escalating to quality team."
        },
        "DELIVERY_SPIKE": {
            "action": "NOTIFY",
            "reason": "Delivery demand spike detected. Notifying logistics partners."
        }
    }

    if trigger_type in actions:
        action_config = actions[trigger_type]
        log_entry = log_agent_action(
            action=action_config["action"],
            reason=action_config["reason"],
            status="auto_triggered"
        )
        return log_entry

    return {}

