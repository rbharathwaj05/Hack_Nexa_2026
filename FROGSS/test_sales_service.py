"""
Quick test script to verify sales analytics service
"""

from backend.services.sales_analytics import SalesAnalyticsService

try:
    print("Initializing Sales Analytics Service...")
    service = SalesAnalyticsService(
        sales_csv_path="ecommerce/sales_transactions.csv",
        products_csv_path="ecommerce/ecom_product_data.csv",
        customers_csv_path="ecommerce/customers.csv"
    )
    
    print("✅ Service initialized successfully!")
    
    print("\nTesting weekly sales...")
    weekly = service.get_weekly_sales(weeks_back=4)
    print(f"✅ Weekly sales: {weekly['total_revenue']:.2f} revenue, {weekly['total_orders']} orders")
    
    print("\nTesting top products...")
    top = service.get_top_products(limit=5)
    print(f"✅ Top products: {len(top)} products found")
    
    print("\n🎉 All tests passed!")
    
except Exception as e:
    print(f"❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()
