# agentic_core/agent/contracts.py

from dataclasses import dataclass, asdict
from typing import Dict, Any, List, Literal

# -------------------------
# Validation Constants
# -------------------------

REQUIRED_INPUT_FIELDS = {
    "timestamp",
    "customer_id",
    "message",
    "nlp",
    "business_state",
    "analytics_events"
}

REQUIRED_NLP_FIELDS = {
    "intent",
    "entities",
    "confidence",
    "text"
}

REQUIRED_BUSINESS_FIELDS = {
    "active_orders",
    "total_revenue",
    "product_inventory",
    "customer_sla_status",
    "recent_complaints"
}

VALID_ACTIONS = {
    "TRACK_ORDER",
    "ESCALATE_TO_SUPPORT",
    "REFUND_ORDER",
    "RESTOCK_PRODUCT",
    "SEND_ALERT",
    "LOG_COMPLAINT",
    "NOTIFY_CUSTOMER",
    "NOTIFY_ADMIN",
    "NO_OP"
}

# -------------------------
# Typed Contracts
# -------------------------

@dataclass
class NLPResult:
    intent: str
    entities: Dict[str, Any]
    confidence: float
    text: str


@dataclass
class BusinessState:
    active_orders: int
    total_revenue: float
    product_inventory: Dict[str, int]
    customer_sla_status: str
    recent_complaints: List[str]


@dataclass
class AnalyticsEvent:
    event_type: str
    severity: str
    description: str
    timestamp: str


@dataclass
class AgentInput:
    timestamp: str
    customer_id: str
    message: str
    nlp: NLPResult
    business_state: BusinessState
    analytics_events: List[AnalyticsEvent]


@dataclass
class AgentOutput:
    action: Literal[
        "TRACK_ORDER",
        "ESCALATE_TO_SUPPORT",
        "REFUND_ORDER",
        "RESTOCK_PRODUCT",
        "SEND_ALERT",
        "LOG_COMPLAINT",
        "NOTIFY_CUSTOMER",
        "NOTIFY_ADMIN",
        "NO_OP"
    ]
    reason: str
    target: str
    priority: int
