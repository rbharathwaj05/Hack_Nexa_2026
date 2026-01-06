# analytics_engine/detectors/product.py
"""
Product anomaly detection.
Monitors for inventory issues, best/worst sellers, and stock anomalies.
"""

from typing import Dict, Any, Optional, List
from analytics_engine.schemas import build_event


# Inventory thresholds
CRITICAL_STOCK_LEVEL = 10
LOW_STOCK_LEVEL = 25
HIGH_STOCK_LEVEL = 500


def detect_critical_stock(product_inventory: Dict[str, int]) -> Optional[Dict[str, Any]]:
    """
    Detect products with critically low stock.
    """
    for product_id, stock in product_inventory.items():
        if stock < CRITICAL_STOCK_LEVEL:
            return build_event(
                event_type="PRODUCT_ANOMALY",
                severity="CRITICAL",
                description=f"Product {product_id} stock critically low: {stock} units. Restock needed immediately.",
                confidence=0.99,
                context={
                    "product_id": product_id,
                    "current_stock": stock,
                    "threshold": CRITICAL_STOCK_LEVEL,
                    "action": "restock"
                }
            )
    return None


def detect_low_stock(product_inventory: Dict[str, int]) -> Optional[Dict[str, Any]]:
    """
    Detect products with low stock.
    """
    for product_id, stock in product_inventory.items():
        if CRITICAL_STOCK_LEVEL <= stock < LOW_STOCK_LEVEL:
            return build_event(
                event_type="PRODUCT_ANOMALY",
                severity="HIGH",
                description=f"Product {product_id} stock low: {stock} units. Consider restocking.",
                confidence=0.85,
                context={
                    "product_id": product_id,
                    "current_stock": stock,
                    "threshold": LOW_STOCK_LEVEL,
                    "action": "restock"
                }
            )
    return None


def detect_overstock(product_inventory: Dict[str, int]) -> Optional[Dict[str, Any]]:
    """
    Detect products with excessive stock.
    """
    for product_id, stock in product_inventory.items():
        if stock > HIGH_STOCK_LEVEL:
            return build_event(
                event_type="PRODUCT_ANOMALY",
                severity="MEDIUM",
                description=f"Product {product_id} overstock: {stock} units. Consider promotions.",
                confidence=0.70,
                context={
                    "product_id": product_id,
                    "current_stock": stock,
                    "threshold": HIGH_STOCK_LEVEL,
                    "action": "promote"
                }
            )
    return None


def detect_product_anomalies(business_state: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Detect all product anomalies.
    Returns list of events.
    """
    events = []
    product_inventory = business_state.get("product_inventory", {})
    
    # Check critical stock first (highest priority)
    critical_event = detect_critical_stock(product_inventory)
    if critical_event:
        events.append(critical_event)
        return events
    
    # Check low stock
    low_event = detect_low_stock(product_inventory)
    if low_event:
        events.append(low_event)
        return events
    
    # Check overstock
    overstock_event = detect_overstock(product_inventory)
    if overstock_event:
        events.append(overstock_event)
    
    return events
