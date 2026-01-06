# analytics_engine/__init__.py
"""
Analytics Engine Module
Event detection, aggregation, and anomaly scheduling.
"""

__version__ = "1.0.0"
__all__ = ["schemas", "detectors", "events", "aggregates", "scheduler"]

from analytics_engine.schemas import build_event
from analytics_engine.events import emit_event, get_events, get_active_alerts
from analytics_engine.aggregates import build_analytics_summary
from analytics_engine.scheduler import get_scheduler, start_scheduler, stop_scheduler
