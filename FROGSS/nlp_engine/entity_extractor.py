# nlp_engine/entity_extractor.py
"""
Entity extraction from customer messages.
Extracts structured information like order IDs, product names, etc.
"""

import re
from typing import Dict, Any

# Pattern definitions
ORDER_ID_PATTERN = r"(?:order|ord)[\s_-]*#?(\d+|[A-Z0-9]+)"
PRODUCT_PATTERN = r"(?:product|item)[\s_-]*(?:name|id)?[\s:]*([a-zA-Z0-9\s]+?)(?:\.|,|$)"
PRODUCT_NAME_KEYWORDS = [
    "laptop", "phone", "tablet", "watch", "headphone", "keyboard",
    "mouse", "monitor", "camera", "printer", "desk", "chair",
    "book", "pen", "notebook", "bag", "shoes", "shirt", "pants"
]


def extract_order_id(message: str) -> str:
    """
    Extract order ID from message.
    Supports formats: ORD123, ORDER 123, order_123, etc.
    """
    msg = message.upper()
    
    # Try exact pattern
    match = re.search(r"ORD[_-]?(\d{3,})", msg)
    if match:
        return f"ORD_{match.group(1)}"
    
    # Try generic order reference
    match = re.search(r"(?:ORDER|ORD)[\s_-]*#?(\d{2,})", msg)
    if match:
        return f"ORD_{match.group(1)}"
    
    # Try order numbers
    match = re.search(r"#(\d{3,})", msg)
    if match:
        return f"ORD_{match.group(1)}"
    
    return ""


def extract_product_name(message: str) -> str:
    """
    Extract product name from message.
    """
    msg = message.lower()
    
    # Check for explicit product references
    for product in PRODUCT_NAME_KEYWORDS:
        if product in msg:
            return product
    
    # Try to extract product name after "product" keyword
    match = re.search(r"(?:product|item)\s+(?:name\s+)?(?:is\s+)?(?:called\s+)?(\w+)", msg)
    if match:
        return match.group(1)
    
    return ""


def extract_entities(message: str) -> Dict[str, Any]:
    """
    Extract all entities from customer message.
    
    Returns dict with keys:
    - order_id: extracted order ID if present
    - product_name: extracted product name if present
    """
    entities = {}
    
    # Extract order ID
    order_id = extract_order_id(message)
    if order_id:
        entities["order_id"] = order_id
    
    # Extract product name
    product_name = extract_product_name(message)
    if product_name:
        entities["product_name"] = product_name
    
    return entities
