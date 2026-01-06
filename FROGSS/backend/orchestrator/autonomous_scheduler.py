# backend/orchestrator/autonomous_scheduler.py
"""
Autonomous scheduler.
Periodically checks for anomalies and triggers agent decisions without human input.
"""

import logging
import threading
import time
from typing import Dict, Any
from datetime import datetime

from backend.services.business_data import get_business_state
from backend.orchestrator.input_builder import build_agent_input
from backend.orchestrator.agent_client import call_agent
from backend.orchestrator.action_executor import execute_action
from analytics_engine.scheduler import get_scheduler as get_analytics_scheduler

logger = logging.getLogger("autonomous_scheduler")

# History of autonomous decisions
AUTONOMOUS_DECISIONS = []


class AutonomousScheduler:
    """
    Self-initiated agent triggering system.
    Periodically checks business state and triggers agent if anomalies detected.
    """
    
    def __init__(self, check_interval: int = 30):
        self.check_interval = check_interval
        self.running = False
        self.thread = None
    
    def start(self):
        """Start scheduler in background thread."""
        if self.running:
            logger.warning("Scheduler already running")
            return
        
        self.running = True
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()
        logger.info(f"Autonomous scheduler started (interval: {self.check_interval}s)")
    
    def stop(self):
        """Stop the scheduler."""
        self.running = False
        if self.thread:
            self.thread.join(timeout=5)
        logger.info("Autonomous scheduler stopped")
    
    def _run(self):
        """Main scheduler loop."""
        while self.running:
            try:
                self._check_and_trigger()
                time.sleep(self.check_interval)
            except Exception as e:
                logger.exception(f"Scheduler error: {e}")
                time.sleep(self.check_interval)
    
    def _check_and_trigger(self):
        """
        Check business state for issues and trigger agent if needed.
        """
        try:
            # Get current business state
            business_state = get_business_state()
            
            # Check for critical issues
            if self._should_trigger(business_state):
                self._trigger_autonomous_agent(business_state)
        
        except Exception as e:
            logger.exception(f"Check and trigger failed: {e}")
    
    def _should_trigger(self, business_state: Dict[str, Any]) -> bool:
        """
        Determine if agent should be triggered.
        Returns True if anomalies detected.
        """
        # Check SLA status
        if business_state.get("customer_sla_status") == "BREACHED":
            return True
        
        # Check for critical inventory
        inventory = business_state.get("product_inventory", {})
        for sku, stock in inventory.items():
            if stock < 10:  # Critical stock
                return True
        
        # Check revenue
        revenue = business_state.get("total_revenue", 0.0)
        if revenue < 3500.0:  # Below baseline
            return True
        
        # Check complaints
        complaints = business_state.get("recent_complaints", [])
        if len(complaints) >= 3:
            return True
        
        return False
    
    def _trigger_autonomous_agent(self, business_state: Dict[str, Any]):
        """
        Trigger agent to handle business issues.
        """
        try:
            # Build synthetic message based on issues detected
            message = self._build_trigger_message(business_state)
            
            # Build agent input
            agent_input = build_agent_input("autonomous_system", message)
            
            # Call agent
            decision = call_agent(agent_input)
            
            # Execute action
            result = execute_action(decision, agent_input)
            
            # Log the autonomous decision
            AUTONOMOUS_DECISIONS.append({
                "timestamp": datetime.utcnow().isoformat(),
                "action": decision.get("action"),
                "reason": decision.get("reason"),
                "result": result
            })
            
            logger.info(f"Autonomous action: {decision.get('action')} ({decision.get('reason')})")
        
        except Exception as e:
            logger.exception(f"Autonomous trigger failed: {e}")
    
    def _build_trigger_message(self, business_state: Dict[str, Any]) -> str:
        """
        Build a message describing the detected issues.
        """
        issues = []
        
        if business_state.get("customer_sla_status") == "BREACHED":
            issues.append("SLA breach detected")
        
        inventory = business_state.get("product_inventory", {})
        for sku, stock in inventory.items():
            if stock < 10:
                issues.append(f"{sku} critical stock")
        
        revenue = business_state.get("total_revenue", 0.0)
        if revenue < 3500.0:
            issues.append(f"Revenue low: {revenue}")
        
        complaints = business_state.get("recent_complaints", [])
        if len(complaints) >= 3:
            issues.append(f"Multiple complaints: {len(complaints)}")
        
        return " | ".join(issues) if issues else "System check"


# Global scheduler instance
_scheduler = None


def get_scheduler() -> AutonomousScheduler:
    """Get or create global scheduler."""
    global _scheduler
    if _scheduler is None:
        _scheduler = AutonomousScheduler(check_interval=30)
    return _scheduler


def start_autonomous_scheduler():
    """Start the global autonomous scheduler."""
    scheduler = get_scheduler()
    scheduler.start()


def stop_autonomous_scheduler():
    """Stop the global autonomous scheduler."""
    scheduler = get_scheduler()
    scheduler.stop()


def get_autonomous_decisions(limit: int = 50) -> list:
    """Get recent autonomous decisions."""
    return AUTONOMOUS_DECISIONS[-limit:]
