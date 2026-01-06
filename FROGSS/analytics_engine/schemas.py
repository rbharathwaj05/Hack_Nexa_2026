# analytics_engine/schemas.py
"""
Data schemas for analytics events.
"""

from typing import Dict, Any, List
from datetime import datetime
from dataclasses import dataclass


@dataclass
class AnalyticsEvent:
    """Base event schema"""
    event_type: str
    severity: str  # LOW, MEDIUM, HIGH, CRITICAL
    description: str
    timestamp: str
    confidence: float
    context: Dict[str, Any]


@dataclass
class DeliveryEvent:
    """Delivery anomaly event"""
    event_type: str = "DELIVERY_ISSUE"
    severity: str = "MEDIUM"
    description: str = ""
    order_id: str = ""
    delay_hours: int = 0
    sla_breach: bool = False
    timestamp: str = ""
    confidence: float = 0.8


@dataclass
class RevenueEvent:
    """Revenue anomaly event"""
    event_type: str = "REVENUE_ANOMALY"
    severity: str = "MEDIUM"
    description: str = ""
    change_percentage: float = 0.0
    expected_revenue: float = 0.0
    actual_revenue: float = 0.0
    timestamp: str = ""
    confidence: float = 0.8


@dataclass
class ProductEvent:
    """Product inventory anomaly event"""
    event_type: str = "PRODUCT_ANOMALY"
    severity: str = "LOW"
    description: str = ""
    product_id: str = ""
    current_stock: int = 0
    expected_stock: int = 0
    action_needed: str = ""  # RESTOCK, ALERT, NONE
    timestamp: str = ""
    confidence: float = 0.8


@dataclass
class CustomerEvent:
    """Customer behavior event"""
    event_type: str = "CUSTOMER_EVENT"
    severity: str = "LOW"
    description: str = ""
    customer_id: str = ""
    event_subtype: str = ""  # COMPLAINT, REFUND, CHURN_RISK
    timestamp: str = ""
    confidence: float = 0.8


def build_event(
    event_type: str,
    severity: str,
    description: str,
    confidence: float = 0.8,
    context: Dict[str, Any] = None
) -> Dict[str, Any]:
    """Helper to build event dict"""
    if context is None:
        context = {}
    
    return {
        "event_type": event_type,
        "severity": severity,
        "description": description,
        "confidence": confidence,
        "timestamp": datetime.utcnow().isoformat(),
        "context": context
    }
