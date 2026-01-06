# backend/orchestrator/input_builder.py
"""
Input builder for Agent Core.
Constructs AgentObservation from various sources.
"""

from typing import Dict, Any
from datetime import datetime
from nlp_engine.nlp_engine import process_message as analyze_text
from backend.services.business_data import get_business_state
from analytics_engine.aggregates import aggregate_analytics_events


def build_agent_input(
    customer_id: str,
    message: str
) -> Dict[str, Any]:
    """
    Build complete agent input from message and business context.
    """
    # Step 1: NLP processing
    nlp_result = analyze_text(message)
    
    # Step 2: Get business state
    business_state = get_business_state()
    
    # Step 3: Get analytics events
    analytics_events = aggregate_analytics_events(business_state)
    
    # Step 4: Assemble agent input
    agent_input = {
        "timestamp": datetime.utcnow().isoformat(),
        "customer_id": customer_id,
        "message": message,
        "nlp": {
            "intent": nlp_result.get("intent", "UNKNOWN"),
            "confidence": nlp_result.get("confidence", 0.0),
            "entities": nlp_result.get("entities", {}),
            "text": nlp_result.get("text", message)
        },
        "business_state": business_state,
        "analytics_events": analytics_events
    }
    
    return agent_input
