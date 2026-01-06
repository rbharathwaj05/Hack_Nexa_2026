# agentic_core/agent/agent_core.py
"""
CORE DECISION ENGINE FOR FROGSS
Deterministic, explainable, autonomous decision-making.

Pattern: OBSERVE → THINK → ACT
"""

from typing import Dict, Any, Tuple, Optional
from datetime import datetime
from .contracts import (
    REQUIRED_INPUT_FIELDS,
    REQUIRED_NLP_FIELDS,
    REQUIRED_BUSINESS_FIELDS,
    VALID_ACTIONS,
)
from .rules import RULES_BY_PRIORITY


# =======================
# Input Validation
# =======================

def validate_input(input_data: dict) -> Tuple[bool, str]:
    """
    Strict input validation.
    Returns (is_valid, error_message)
    """
    if not isinstance(input_data, dict):
        return False, "Input must be a dictionary"
    
    # Check top-level fields
    missing_fields = REQUIRED_INPUT_FIELDS - set(input_data.keys())
    if missing_fields:
        return False, f"Missing fields: {missing_fields}"
    
    # Check NLP block
    nlp = input_data.get("nlp")
    if not isinstance(nlp, dict):
        return False, "NLP block must be a dictionary"
    missing_nlp = REQUIRED_NLP_FIELDS - set(nlp.keys())
    if missing_nlp:
        return False, f"Missing NLP fields: {missing_nlp}"
    
    # Check business state block
    business = input_data.get("business_state")
    if not isinstance(business, dict):
        return False, "business_state block must be a dictionary"
    missing_business = REQUIRED_BUSINESS_FIELDS - set(business.keys())
    if missing_business:
        return False, f"Missing business_state fields: {missing_business}"
    
    # Check analytics_events is a list
    analytics = input_data.get("analytics_events")
    if not isinstance(analytics, list):
        return False, "analytics_events must be a list"
    
    return True, ""


# =======================
# Core Decision Engine
# =======================

def agent_decide(input_data: dict) -> Dict[str, Any]:
    """
    CORE AGENTIC DECISION ENGINE
    
    Input: Structured observation (dict)
    Output: {
        "action": str (one of VALID_ACTIONS),
        "reason": str,
        "target": str,
        "priority": int,
        "timestamp": str,
        "explainability": dict
    }
    
    Process:
    1. Validate input structure
    2. Check rules in priority order
    3. Execute first matching rule
    4. Return action with explainability
    """
    
    # GATE 1: Input validation
    is_valid, error_msg = validate_input(input_data)
    if not is_valid:
        return {
            "action": "NO_OP",
            "reason": f"Invalid input: {error_msg}",
            "target": "system",
            "priority": 0,
            "timestamp": datetime.utcnow().isoformat(),
            "explainability": {
                "validation_failed": True,
                "error": error_msg
            }
        }
    
    # GATE 2: Rule evaluation in priority order
    for rule_index, rule in enumerate(RULES_BY_PRIORITY):
        decision = rule(input_data)
        
        # Skip if rule doesn't apply
        if decision is None:
            continue
        
        action, reason = decision
        
        # GATE 3: Action validation
        if action not in VALID_ACTIONS:
            return {
                "action": "NO_OP",
                "reason": f"Rule returned invalid action: {action}",
                "target": "system",
                "priority": 0,
                "timestamp": datetime.utcnow().isoformat(),
                "explainability": {
                    "validation_failed": True,
                    "rule_index": rule_index,
                    "rule_name": rule.__name__,
                    "invalid_action": action
                }
            }
        
        # SUCCESS: Return decision with full explainability
        return {
            "action": action,
            "reason": reason,
            "target": input_data.get("customer_id", "unknown"),
            "priority": rule_index + 1,
            "timestamp": datetime.utcnow().isoformat(),
            "explainability": {
                "matched_rule": rule.__name__,
                "rule_priority": rule_index + 1,
                "total_rules_checked": rule_index + 1,
                "intent": input_data.get("nlp", {}).get("intent", ""),
                "intent_confidence": input_data.get("nlp", {}).get("confidence", 0),
                "sla_status": input_data.get("business_state", {}).get("customer_sla_status", ""),
                "anomalies_detected": len(input_data.get("analytics_events", []))
            }
        }
    
    # DEFAULT: No rule matched, safe fallback
    return {
        "action": "NO_OP",
        "reason": "No decision rule matched. No action taken.",
        "target": input_data.get("customer_id", "unknown"),
        "priority": 0,
        "timestamp": datetime.utcnow().isoformat(),
        "explainability": {
            "matched_rule": "fallback",
            "rule_priority": 0,
            "total_rules_checked": len(RULES_BY_PRIORITY),
            "intent": input_data.get("nlp", {}).get("intent", ""),
            "intent_confidence": input_data.get("nlp", {}).get("confidence", 0)
        }
    }


def explain_decision(decision: Dict[str, Any]) -> str:
    """
    Convert decision to human-readable explanation.
    """
    return (
        f"Action: {decision['action']}\n"
        f"Reason: {decision['reason']}\n"
        f"Priority: {decision['priority']}\n"
        f"Matched Rule: {decision['explainability'].get('matched_rule', 'unknown')}\n"
        f"Timestamp: {decision['timestamp']}"
    )
