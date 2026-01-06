# analytics_engine/detectors/__init__.py
"""
Detectors Module
Event detectors for SLA, revenue, product, and customer anomalies.
"""

__all__ = ["delivery", "revenue", "product", "customer"]

from analytics_engine.detectors.delivery import (
	detect_sla_breach,
	detect_delivery_delay,
	detect_delivery_anomalies,
)
from analytics_engine.detectors.revenue import (
	detect_revenue_drop,
	detect_revenue_spike,
	detect_revenue_anomalies,
)
from analytics_engine.detectors.product import (
	detect_critical_stock,
	detect_low_stock,
	detect_overstock,
	detect_product_anomalies,
)
from analytics_engine.detectors.customer import (
	detect_complaints,
	detect_customer_anomalies,
)
