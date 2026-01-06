# backend/api/routes.py
"""FastAPI routes for FROGSS agentic system."""

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List, Dict, Any
import logging

try:
    from backend.orchestrator.input_builder import build_agent_input
    from backend.orchestrator.agent_client import call_agent
    from backend.orchestrator.action_executor import execute_action, get_action_log
    from backend.services.business_data import get_all_products, get_product_info
    from analytics_engine.aggregates import build_analytics_summary
    from analytics_engine.events import get_active_alerts, acknowledge_alert
    from agentic_core.agent.agent_core import validate_input
except ImportError as e:
    logging.warning(f"Import error: {e}")

logger = logging.getLogger("api")

try:
    from backend.services.gemini_service import GeminiService
    from backend.services.customer_dataset import get_customer_by_id
    from backend.services.nlp_stub import analyze_text
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

_gemini_service = None

def get_gemini_service():
    global _gemini_service
    if _gemini_service is None and GEMINI_AVAILABLE:
        try:
            _gemini_service = GeminiService()
        except Exception as e:
            logger.warning(f"Could not initialize Gemini service: {e}")
    return _gemini_service

class MessageRequest(BaseModel):
    customer_id: str
    message: str

class MessageResponse(BaseModel):
    action: str
    reason: str
    matched_rule: Optional[int] = None
    rule_priority: Optional[int] = None
    confidence: Optional[float] = None
    intent: Optional[str] = None
    timestamp: str
    gemini_response: Optional[str] = None

class AnalyticsSummaryResponse(BaseModel):
    timestamp: str
    total_events: int
    active_alerts: int
    revenue_metrics: Dict[str, Any]
    delivery_metrics: Dict[str, Any]
    customer_metrics: Dict[str, Any]

class AlertResponse(BaseModel):
    alerts: List[Dict[str, Any]]
    count: int

class ActionLogResponse(BaseModel):
    actions: List[Dict[str, Any]]
    count: int

class SystemStatusResponse(BaseModel):
    status: str
    timestamp: str
    service: str
    version: str
    autonomous_monitoring: str
    product_count: int
    critical_alerts: int
    recent_actions: int

router = APIRouter()

@router.post("/message", response_model=MessageResponse)
async def process_message(request: MessageRequest):
    try:
        if not request.customer_id or not request.message:
            raise HTTPException(status_code=400, detail="customer_id and message required")
        
        gemini_response = None
        
        try:
            if GEMINI_AVAILABLE:
                intent_result = analyze_text(request.message)
                intent = intent_result.get("intent", "UNKNOWN") if intent_result else "UNKNOWN"
                delivery_keywords = ["delayed", "delay", "late", "where is", "track", "delivery", "not received"]
                is_delivery_issue = any(keyword in request.message.lower() for keyword in delivery_keywords) or intent == "DELIVERY_ISSUE"
                
                if is_delivery_issue:
                    gemini_service = get_gemini_service()
                    if gemini_service:
                        try:
                            customer_gender = None
                            try:
                                if GEMINI_AVAILABLE:
                                    customer = get_customer_by_id(request.customer_id)
                                    if customer:
                                        customer_gender = customer.get("gender", "male")
                            except:
                                customer_gender = "male"
                            
                            analysis = gemini_service.analyze_delivery_issue(
                                order_id="ORD123",
                                issue_description=request.message,
                                customer_id=request.customer_id,
                                gender=customer_gender
                            )
                            
                            if analysis and analysis.get("success"):
                                gemini_response = analysis.get("full_response", "")
                            elif analysis:
                                gemini_response = analysis.get("fallback_response", "")
                        except Exception as e:
                            logger.warning(f"Gemini service error: {e}")
        except Exception as e:
            logger.warning(f"Intent classification error: {e}")
        
        agent_input = build_agent_input(request.customer_id, request.message)
        is_valid, error_msg = validate_input(agent_input)
        if not is_valid:
            raise HTTPException(status_code=400, detail=f"Invalid input: {error_msg}")
        
        decision = call_agent(agent_input)
        execute_action(decision, agent_input)
        
        return MessageResponse(
            action=decision.get("action", "NO_OP"),
            reason=decision.get("reason", "Unknown"),
            matched_rule=decision.get("matched_rule", 0),
            rule_priority=decision.get("rule_priority", 0),
            confidence=decision.get("confidence", 0.0),
            intent=decision.get("intent", "UNKNOWN"),
            timestamp=datetime.utcnow().isoformat(),
            gemini_response=gemini_response
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.exception(f"Error processing message: {e}")
        raise HTTPException(status_code=500, detail=f"Error processing message: {str(e)}")

@router.get("/analytics/summary", response_model=AnalyticsSummaryResponse)
async def get_analytics_summary():
    try:
        summary = build_analytics_summary()
        return AnalyticsSummaryResponse(
            timestamp=datetime.utcnow().isoformat(),
            total_events=summary.get("total_events", 0),
            active_alerts=summary.get("active_alerts", 0),
            revenue_metrics=summary.get("revenue_metrics", {}),
            delivery_metrics=summary.get("delivery_metrics", {}),
            customer_metrics=summary.get("customer_metrics", {})
        )
    except Exception as e:
        logger.exception(f"Error getting analytics summary: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/analytics/alerts", response_model=AlertResponse)
async def get_alerts(acknowledged: bool = Query(False)):
    try:
        alerts = get_active_alerts(acknowledged=acknowledged)
        return AlertResponse(alerts=alerts, count=len(alerts))
    except Exception as e:
        logger.exception(f"Error getting alerts: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/analytics/actions", response_model=ActionLogResponse)
async def get_actions(limit: int = Query(50, ge=1, le=500)):
    try:
        actions = get_action_log(limit=limit)
        return ActionLogResponse(actions=actions, count=len(actions))
    except Exception as e:
        logger.exception(f"Error getting actions: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/analytics/alerts/{alert_id}/acknowledge")
async def acknowledge_alert_endpoint(alert_id: str):
    try:
        acknowledge_alert(alert_id)
        return {"status": "acknowledged", "alert_id": alert_id}
    except Exception as e:
        logger.exception(f"Error acknowledging alert: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/test-nlp")
async def test_nlp():
    try:
        if GEMINI_AVAILABLE:
            nlp_result = analyze_text("Where is my order ORD123?")
            intent_result = {"intent": nlp_result.get("intent"), "confidence": nlp_result.get("confidence")}
            entities_result = nlp_result.get("entities", {})
        else:
            intent_result = {"intent": "UNKNOWN", "confidence": 0.0}
            entities_result = {}
        
        return {
            "test_message": "Where is my order ORD123?",
            "intent": intent_result,
            "entities": entities_result,
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        logger.exception(f"Error testing NLP: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/products")
async def get_products(limit: int = Query(100, ge=1, le=1000)):
    try:
        products = get_all_products(limit=limit)
        return {"products": products, "count": len(products)}
    except Exception as e:
        logger.exception(f"Error getting products: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/products/{product_id}")
async def get_product(product_id: str):
    try:
        product = get_product_info(product_id)
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        return product
    except HTTPException:
        raise
    except Exception as e:
        logger.exception(f"Error getting product: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status", response_model=SystemStatusResponse)
async def get_system_status():
    try:
        products = get_all_products()
        alerts = get_active_alerts()
        actions = get_action_log(limit=10)
        
        return SystemStatusResponse(
            status="healthy",
            timestamp=datetime.utcnow().isoformat(),
            service="Agentic AI System",
            version="1.0.0",
            autonomous_monitoring="active",
            product_count=len(products),
            critical_alerts=len([a for a in alerts if a.get("severity") == "critical"]),
            recent_actions=len(actions)
        )
    except Exception as e:
        logger.exception(f"Error getting system status: {e}")
        raise HTTPException(status_code=500, detail=str(e))