# analytics_engine/scheduler.py
"""
Analytics scheduler.
Runs periodically (every 30 seconds) to detect anomalies and emit events.
"""

import threading
import time
from typing import Dict, Any, Callable, Optional
from datetime import datetime

from .aggregates import aggregate_analytics_events
from .events import emit_event


class AnalyticsScheduler:
    """
    Periodic analytics runner.
    Detects anomalies in business state and emits events.
    """
    
    def __init__(self, interval_seconds: int = 30):
        self.interval_seconds = interval_seconds
        self.running = False
        self.thread: Optional[threading.Thread] = None
        self.business_state_provider: Optional[Callable] = None
        self.agent_callback: Optional[Callable] = None
    
    def set_business_state_provider(self, provider: Callable) -> None:
        """
        Set the function that provides current business state.
        """
        self.business_state_provider = provider
    
    def set_agent_callback(self, callback: Callable) -> None:
        """
        Set callback to notify agent of events.
        """
        self.agent_callback = callback
    
    def start(self) -> None:
        """
        Start the scheduler in a background thread.
        """
        if self.running:
            return
        
        self.running = True
        self.thread = threading.Thread(target=self._run_loop, daemon=True)
        self.thread.start()
        print(f"[AnalyticsScheduler] Started (interval: {self.interval_seconds}s)")
    
    def stop(self) -> None:
        """
        Stop the scheduler.
        """
        self.running = False
        if self.thread:
            self.thread.join(timeout=5)
        print("[AnalyticsScheduler] Stopped")
    
    def _run_loop(self) -> None:
        """
        Main scheduler loop.
        Runs every interval_seconds.
        """
        while self.running:
            try:
                self._run_analytics()
            except Exception as e:
                print(f"[AnalyticsScheduler] Error: {e}")
            
            time.sleep(self.interval_seconds)
    
    def _run_analytics(self) -> None:
        """
        Execute analytics cycle.
        """
        # Get current business state
        if not self.business_state_provider:
            return
        
        try:
            business_state = self.business_state_provider()
        except Exception as e:
            print(f"[AnalyticsScheduler] Failed to get business state: {e}")
            return
        
        # Aggregate analytics events
        try:
            events = aggregate_analytics_events(business_state)
        except Exception as e:
            print(f"[AnalyticsScheduler] Aggregation failed: {e}")
            return
        
        # Emit events
        for event in events:
            try:
                emit_event(event)
            except Exception as e:
                print(f"[AnalyticsScheduler] Event emission failed: {e}")
        
        # Notify agent if callback is set
        if events and self.agent_callback:
            try:
                self.agent_callback(events)
            except Exception as e:
                print(f"[AnalyticsScheduler] Agent callback failed: {e}")


# Global scheduler instance
_scheduler: Optional[AnalyticsScheduler] = None


def get_scheduler() -> AnalyticsScheduler:
    """
    Get or create the global scheduler instance.
    """
    global _scheduler
    if _scheduler is None:
        _scheduler = AnalyticsScheduler(interval_seconds=30)
    return _scheduler


def start_scheduler() -> None:
    """
    Start the global analytics scheduler.
    """
    scheduler = get_scheduler()
    scheduler.start()


def stop_scheduler() -> None:
    """
    Stop the global analytics scheduler.
    """
    global _scheduler
    if _scheduler:
        _scheduler.stop()
        _scheduler = None
