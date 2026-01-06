"""
Generate synthetic sales transaction data from product catalog
"""

import pandas as pd
import random
from datetime import datetime, timedelta
import sys
import os

def generate_sales_transactions(
    products_csv: str,
    output_csv: str,
    num_transactions: int = 10000
):
    """Generate realistic sales transactions"""
    
    print(f"Loading products from {products_csv}...")
    products_df = pd.read_csv(products_csv, nrows=5000)  # Use subset for faster processing
    
    print(f"Generating {num_transactions} transactions...")
    
    transactions = []
    
    # Date range: last 2 years
    end_date = datetime.now()
    start_date = end_date - timedelta(days=730)
    
    for i in range(num_transactions):
        # Random product
        product = products_df.sample(n=1).iloc[0]
        
        # Random date
        random_days = random.randint(0, 730)
        transaction_date = start_date + timedelta(days=random_days)
        
        # Random customer
        customer_id = f"CUST{random.randint(1, 1000):04d}"
        
        # Quantity (weighted towards 1-2 items)
        quantity = random.choices(
            [1, 2, 3, 4, 5],
            weights=[50, 30, 10, 5, 5]
        )[0]
        
        # Price (based on product type)
        base_price = random.uniform(100, 10000)
        unit_price = round(base_price, 2)
        total_amount = round(unit_price * quantity, 2)
        
        # Order status (weighted towards delivered)
        order_status = random.choices(
            ['Delivered', 'In Transit', 'Delayed', 'Cancelled'],
            weights=[70, 15, 10, 5]
        )[0]
        
        # Delivery dates
        if order_status == 'Delivered':
            delivery_date = transaction_date + timedelta(days=random.randint(1, 7))
            expected_delivery_date = transaction_date + timedelta(days=5)
        elif order_status == 'In Transit':
            delivery_date = None
            expected_delivery_date = transaction_date + timedelta(days=random.randint(1, 5))
        elif order_status == 'Delayed':
            delivery_date = None
            expected_delivery_date = transaction_date + timedelta(days=random.randint(5, 10))
        else:  # Cancelled
            delivery_date = None
            expected_delivery_date = None
        
        # Delay reason (if delayed)
        delay_reasons = [
            'Weather conditions affecting delivery routes',
            'Heavy traffic in delivery area',
            'Logistics delay at distribution center',
            'Warehouse processing delay',
            'Address verification required',
            'Customs clearance in progress',
            'Courier unavailability in your area',
            'High volume of orders during peak season'
        ]
        delay_reason = random.choice(delay_reasons) if order_status == 'Delayed' else None
        
        transaction = {
            'transaction_id': f'TXN{i:06d}',
            'item_id': product['item_id'],
            'customer_id': customer_id,
            'quantity': quantity,
            'unit_price': unit_price,
            'total_amount': total_amount,
            'transaction_date': transaction_date.strftime('%Y-%m-%d %H:%M:%S'),
            'order_status': order_status,
            'delivery_date': delivery_date.strftime('%Y-%m-%d') if delivery_date else '',
            'expected_delivery_date': expected_delivery_date.strftime('%Y-%m-%d') if expected_delivery_date else '',
            'delay_reason': delay_reason if delay_reason else ''
        }
        
        transactions.append(transaction)
        
        if (i + 1) % 1000 == 0:
            print(f"Generated {i + 1}/{num_transactions} transactions...")
    
    # Create DataFrame
    transactions_df = pd.DataFrame(transactions)
    
    # Save to CSV
    print(f"Saving to {output_csv}...")
    transactions_df.to_csv(output_csv, index=False)
    
    print(f"\n✅ Successfully generated {num_transactions} transactions!")
    print(f"\nSummary:")
    print(f"  Total Revenue: ₹{transactions_df['total_amount'].sum():,.2f}")
    print(f"  Avg Order Value: ₹{transactions_df['total_amount'].mean():,.2f}")
    print(f"  Status Distribution:")
    print(transactions_df['order_status'].value_counts())
    
    return transactions_df

if __name__ == "__main__":
    # Paths
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    products_csv = os.path.join(base_dir, "ecommerce", "ecom_product_data.csv")
    output_csv = os.path.join(base_dir, "ecommerce", "sales_transactions.csv")
    
    # Generate data
    generate_sales_transactions(products_csv, output_csv, num_transactions=10000)
    
    print("\n✅ Sales data generation complete!")
