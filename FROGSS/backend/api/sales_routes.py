"""
Sales API Routes
Endpoints for sales analytics and reporting
"""

from fastapi import APIRouter, HTTPException, Query
from typing import Optional
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/sales", tags=["sales"])

# Global service instance (initialized in app.py)
sales_service = None

def init_sales_service(service):
    """Initialize sales service"""
    global sales_service
    sales_service = service
    logger.info("Sales routes initialized")

@router.get("/weekly")
async def get_weekly_sales(weeks_back: int = Query(4, ge=1, le=52)):
    """Get weekly sales report"""
    try:
        if sales_service is None:
            raise HTTPException(status_code=500, detail="Sales service not initialized")
        
        result = sales_service.get_weekly_sales(weeks_back)
        return result
    except Exception as e:
        logger.error(f"Weekly sales error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/monthly")
async def get_monthly_sales(months_back: int = Query(12, ge=1, le=36)):
    """Get monthly sales report"""
    try:
        if sales_service is None:
            raise HTTPException(status_code=500, detail="Sales service not initialized")
        
        result = sales_service.get_monthly_sales(months_back)
        return result
    except Exception as e:
        logger.error(f"Monthly sales error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/yearly")
async def get_yearly_sales(years_back: int = Query(3, ge=1, le=10)):
    """Get yearly sales report"""
    try:
        if sales_service is None:
            raise HTTPException(status_code=500, detail="Sales service not initialized")
        
        result = sales_service.get_yearly_sales(years_back)
        return result
    except Exception as e:
        logger.error(f"Yearly sales error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/product/{item_id}")
async def get_product_sales(item_id: str):
    """Get sales for specific product"""
    try:
        if sales_service is None:
            raise HTTPException(status_code=500, detail="Sales service not initialized")
        
        result = sales_service.get_product_sales(item_id)
        
        if 'error' in result:
            raise HTTPException(status_code=404, detail=result['error'])
        
        return result
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Product sales error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/top-products")
async def get_top_products(
    limit: int = Query(10, ge=1, le=100),
    metric: str = Query("revenue", regex="^(revenue|quantity)$")
):
    """Get top selling products"""
    try:
        if sales_service is None:
            raise HTTPException(status_code=500, detail="Sales service not initialized")
        
        result = sales_service.get_top_products(limit, metric)
        return {"products": result, "count": len(result)}
    except Exception as e:
        logger.error(f"Top products error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/customer/{customer_id}")
async def get_customer_info(customer_id: str):
    """Get customer information and purchase history"""
    try:
        if sales_service is None:
            raise HTTPException(status_code=500, detail="Sales service not initialized")
        
        result = sales_service.get_customer_info(customer_id)
        
        if 'error' in result:
            raise HTTPException(status_code=404, detail=result['error'])
        
        return result
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Customer info error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
