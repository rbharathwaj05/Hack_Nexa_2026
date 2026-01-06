# backend/services/business_data.py
"""
Business data service.
Loads and provides access to business state (orders, revenue, inventory, etc.)
"""

import os
import csv
from typing import Dict, Any, List, Optional
from datetime import datetime

# Global business state
BUSINESS_STATE = {
    "active_orders": 15,
    "total_revenue": 4500.0,
    "product_inventory": {
        "SKU_001": 45,
        "SKU_002": 180,
        "SKU_003": 8,  # Low stock
        "SKU_004": 600,  # Overstock
        "SKU_005": 52
    },
    "customer_sla_status": "ACTIVE",
    "recent_complaints": []
}

# Product catalog from CSV
PRODUCT_CATALOG = {}


def load_product_catalog() -> Dict[str, Any]:
    """
    Load product data from ecommerce CSV.
    """
    csv_path = os.path.join(os.path.dirname(__file__), "..", "..", "ecommerce", "ecom_product_data.csv")
    
    if not os.path.exists(csv_path):
        print(f"Warning: Product CSV not found at {csv_path}")
        return {}
    
    catalog = {}
    try:
        with open(csv_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                sku = row.get("SKU", row.get("product_id", ""))
                if sku:
                    catalog[sku] = row
    except Exception as e:
        print(f"Error loading product catalog: {e}")
    
    return catalog


def get_business_state() -> Dict[str, Any]:
    """
    Get current business state.
    This is what the agent observes.
    """
    return BUSINESS_STATE.copy()


def update_business_state(updates: Dict[str, Any]) -> None:
    """
    Update business state (used by backend for tracking changes).
    """
    global BUSINESS_STATE
    BUSINESS_STATE.update(updates)


def add_complaint(customer_id: str, complaint: str) -> None:
    """
    Log a customer complaint.
    """
    global BUSINESS_STATE
    if "recent_complaints" not in BUSINESS_STATE:
        BUSINESS_STATE["recent_complaints"] = []
    
    BUSINESS_STATE["recent_complaints"].append({
        "customer_id": customer_id,
        "complaint": complaint,
        "timestamp": datetime.utcnow().isoformat()
    })
    
    # Keep only last 10 complaints
    BUSINESS_STATE["recent_complaints"] = BUSINESS_STATE["recent_complaints"][-10:]


def set_sla_status(status: str) -> None:
    """
    Update customer SLA status.
    """
    global BUSINESS_STATE
    if status in ["ACTIVE", "AT_RISK", "BREACHED"]:
        BUSINESS_STATE["customer_sla_status"] = status


def get_product_info(sku: str) -> Dict[str, Any]:
    """
    Get product information from catalog.
    """
    if not PRODUCT_CATALOG:
        globals()["PRODUCT_CATALOG"] = load_product_catalog()
    
    return PRODUCT_CATALOG.get(sku, {})


def get_all_products() -> List[Dict[str, Any]]:
    """
    Get all products from catalog.
    """
    if not PRODUCT_CATALOG:
        globals()["PRODUCT_CATALOG"] = load_product_catalog()
    
    return list(PRODUCT_CATALOG.values())


# Load catalog on import
PRODUCT_CATALOG = load_product_catalog()

