# backend/orchestrator/agent_client.py

import logging
from typing import Dict

from agentic_core.agent.agent_core import agent_decide
from agentic_core.agent.contracts import (
    REQUIRED_INPUT_FIELDS,
    VALID_ACTIONS,
)

logger = logging.getLogger("agent_client")


def call_agent(agent_input: Dict) -> Dict:
    """
    Single legal entrypoint to the Agent Core.
    Enforces contracts and protects the system.
    """

    # --- Validate input ---
    if not isinstance(agent_input, dict):
        raise ValueError("Agent input must be a dictionary")

    missing = REQUIRED_INPUT_FIELDS - agent_input.keys()
    if missing:
        raise ValueError(f"Missing agent input fields: {missing}")

    logger.info("Calling Agent Core")

    # --- Call agent core safely ---
    try:
        decision = agent_decide(agent_input)
    except Exception as e:
        logger.exception("Agent Core crashed")
        return {
            "action": "ESCALATE",
            "reason": f"Agent failure: {str(e)}"
        }

    # --- Validate agent output ---
    if not isinstance(decision, dict):
        raise ValueError("Agent output must be a dictionary")

    action = decision.get("action")
    if action not in VALID_ACTIONS:
        raise ValueError(f"Invalid agent action returned: {action}")

    if "reason" not in decision:
        raise ValueError("Agent decision missing reason")

    logger.info(f"Agent decision: {action}")

    return decision
