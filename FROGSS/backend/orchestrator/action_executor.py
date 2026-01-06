# backend/orchestrator/action_executor.py
"""
Action execution layer.
Safely executes agent decisions and logs all actions for audit trail.
"""

import logging
from typing import Dict, Any
from datetime import datetime
from backend.services.business_data import add_complaint, set_sla_status
from analytics_engine.events import emit_event

logger = logging.getLogger("action_executor")

# Action execution log
ACTION_LOG = []


def log_action(action: str, customer_id: str, reason: str, success: bool) -> None:
    """
    Log executed action for audit trail.
    """
    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "action": action,
        "customer_id": customer_id,
        "reason": reason,
        "success": success
    }
    ACTION_LOG.append(log_entry)
    logger.info(f"Action logged: {action} for {customer_id}")


def execute_action(decision: Dict[str, Any], agent_input: Dict[str, Any]) -> Dict[str, Any]:
    """
    Execute the action decided by Agent Core.
    
    Actions:
    - TRACK_ORDER: Respond with order status
    - ESCALATE_TO_SUPPORT: Create support ticket
    - REFUND_ORDER: Initiate refund
    - RESTOCK_PRODUCT: Alert inventory team
    - SEND_ALERT: Send admin alert
    - LOG_COMPLAINT: Log customer complaint
    - NOTIFY_CUSTOMER: Send customer notification
    - NOTIFY_ADMIN: Send admin notification
    - NO_OP: No action
    """
    action = decision.get("action", "NO_OP")
    reason = decision.get("reason", "")
    customer_id = agent_input.get("customer_id", "unknown")
    entities = agent_input.get("nlp", {}).get("entities", {})
    
    result = {
        "action": action,
        "customer_id": customer_id,
        "timestamp": datetime.utcnow().isoformat(),
        "success": True,
        "message": ""
    }
    
    try:
        # TRACK_ORDER
        if action == "TRACK_ORDER":
            order_id = entities.get("order_id", "UNKNOWN")
            result["message"] = f"Tracking order {order_id}"
            log_action(action, customer_id, reason, True)
        
        # ESCALATE_TO_SUPPORT
        elif action == "ESCALATE_TO_SUPPORT":
            result["message"] = "Customer escalated to support team"
            log_action(action, customer_id, reason, True)
        
        # REFUND_ORDER
        elif action == "REFUND_ORDER":
            order_id = entities.get("order_id", "UNKNOWN")
            result["message"] = f"Refund initiated for order {order_id}"
            log_action(action, customer_id, reason, True)
        
        # RESTOCK_PRODUCT
        elif action == "RESTOCK_PRODUCT":
            result["message"] = "Restock alert sent to inventory team"
            log_action(action, customer_id, reason, True)
        
        # SEND_ALERT
        elif action == "SEND_ALERT":
            emit_event({
                "event_type": "AGENT_ALERT",
                "severity": "MEDIUM",
                "description": reason,
                "confidence": decision.get("priority", 5) / 10.0
            })
            result["message"] = "Alert sent to admins"
            log_action(action, customer_id, reason, True)
        
        # LOG_COMPLAINT
        elif action == "LOG_COMPLAINT":
            add_complaint(customer_id, agent_input.get("message", ""))
            result["message"] = "Customer complaint logged"
            log_action(action, customer_id, reason, True)
        
        # NOTIFY_CUSTOMER
        elif action == "NOTIFY_CUSTOMER":
            result["message"] = f"Customer notified: {reason}"
            log_action(action, customer_id, reason, True)
        
        # NOTIFY_ADMIN
        elif action == "NOTIFY_ADMIN":
            emit_event({
                "event_type": "ADMIN_NOTIFICATION",
                "severity": "HIGH",
                "description": f"Customer {customer_id}: {reason}",
                "confidence": 0.9
            })
            result["message"] = f"Admin notified: {reason}"
            log_action(action, customer_id, reason, True)
        
        # NO_OP
        elif action == "NO_OP":
            result["message"] = "No action taken"
            log_action(action, customer_id, reason, True)
        
        else:
            result["success"] = False
            result["message"] = f"Unknown action: {action}"
            log_action(action, customer_id, reason, False)
    
    except Exception as e:
        result["success"] = False
        result["message"] = f"Execution failed: {str(e)}"
        log_action(action, customer_id, f"{reason} [ERROR: {str(e)}]", False)
        logger.exception(f"Action execution failed for {action}")
    
    return result


def get_action_log(limit: int = 100) -> list:
    """
    Get recent action log entries.
    """
    return ACTION_LOG[-limit:]


def clear_action_log() -> None:
    """
    Clear action log.
    """
    global ACTION_LOG
    ACTION_LOG.clear()

