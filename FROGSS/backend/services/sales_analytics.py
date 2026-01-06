"""
Sales Analytics Service
Analyzes sales data from CSV files to provide insights and reports
"""

import pandas as pd
import os
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)


class SalesAnalyticsService:
    """Service for analyzing sales data"""
    
    def __init__(self, sales_csv_path, products_csv_path, customers_csv_path):
        """Initialize with paths to CSV files"""
        self.sales_csv_path = sales_csv_path
        self.products_csv_path = products_csv_path
        self.customers_csv_path = customers_csv_path
        
        # Load only essential data at startup
        logger.info(f"Loading sales data from {sales_csv_path}")
        self.sales_df = pd.read_csv(sales_csv_path, parse_dates=['transaction_date'])
        
        logger.info(f"Loading customers data from {customers_csv_path}")
        self.customers_df = pd.read_csv(customers_csv_path)
        
        # Products will be loaded on-demand (lazy loading)
        self._products_df = None
        
        logger.info(f"Loaded {len(self.sales_df)} transactions, {len(self.customers_df)} customers")
        logger.info(f"Products will be loaded on-demand (224MB file)")
    
    @property
    def products_df(self):
        """Lazy load products dataframe only when needed"""
        if self._products_df is None:
            logger.info(f"Loading products data from {self.products_csv_path} (this may take a moment...)")
            self._products_df = pd.read_csv(self.products_csv_path)
            logger.info(f"Loaded {len(self._products_df)} products")
        return self._products_df
    
    def get_weekly_sales(self, weeks_back=4):
        """Get weekly sales aggregated"""
        try:
            end_date = datetime.now()
            start_date = end_date - timedelta(weeks=weeks_back)
            
            # Filter sales within date range
            mask = (self.sales_df['transaction_date'] >= start_date) & (self.sales_df['transaction_date'] <= end_date)
            filtered_sales = self.sales_df[mask].copy()
            
            # Add week information
            filtered_sales['week'] = filtered_sales['transaction_date'].dt.isocalendar().week
            filtered_sales['year'] = filtered_sales['transaction_date'].dt.year
            filtered_sales['week_label'] = filtered_sales['transaction_date'].dt.strftime('Week %W')
            
            # Aggregate by week
            weekly_agg = filtered_sales.groupby(['year', 'week', 'week_label']).agg({
                'transaction_id': 'count',
                'quantity': 'sum',
                'total_amount': 'sum'
            }).reset_index()
            
            weekly_agg = weekly_agg.sort_values(['year', 'week'])
            
            return {
                'period': f'Last {weeks_back} weeks',
                'total_revenue': float(filtered_sales['total_amount'].sum()),
                'total_orders': int(len(filtered_sales)),
                'total_quantity': int(filtered_sales['quantity'].sum()),
                'avg_order_value': float(filtered_sales['total_amount'].mean()) if len(filtered_sales) > 0 else 0,
                'data': weekly_agg.to_dict('records')
            }
        except Exception as e:
            logger.error(f"Error in get_weekly_sales: {e}")
            raise
    
    def get_monthly_sales(self, months_back=12):
        """Get monthly sales aggregated"""
        try:
            end_date = datetime.now()
            start_date = end_date - timedelta(days=months_back *  30)
            
            # Filter sales
            mask = (self.sales_df['transaction_date'] >= start_date) & (self.sales_df['transaction_date'] <= end_date)
            filtered_sales = self.sales_df[mask].copy()
            
            # Add month information
            filtered_sales['month'] = filtered_sales['transaction_date'].dt.strftime('%Y-%m')
            
            # Aggregate by month
            monthly_agg = filtered_sales.groupby('month').agg({
                'transaction_id': 'count',
                'quantity': 'sum',
                'total_amount': 'sum'
            }).reset_index()
            
            monthly_agg = monthly_agg.sort_values('month')
            
            return {
                'period': f'Last {months_back} months',
                'total_revenue': float(filtered_sales['total_amount'].sum()),
                'total_orders': int(len(filtered_sales)),
                'total_quantity': int(filtered_sales['quantity'].sum()),
                'avg_order_value': float(filtered_sales['total_amount'].mean()) if len(filtered_sales) > 0 else 0,
                'data': monthly_agg.to_dict('records')
            }
        except Exception as e:
            logger.error(f"Error in get_monthly_sales: {e}")
            raise
    
    def get_yearly_sales(self, years_back=3):
        """Get yearly sales aggregated"""
        try:
            end_date = datetime.now()
            start_date = end_date - timedelta(days=years_back * 365)
            
            # Filter sales
            mask = (self.sales_df['transaction_date'] >= start_date) & (self.sales_df['transaction_date'] <= end_date)
            filtered_sales = self.sales_df[mask].copy()
            
            # Add year information
            filtered_sales['year'] = filtered_sales['transaction_date'].dt.year
            
            # Aggregate by year
            yearly_agg = filtered_sales.groupby('year').agg({
                'transaction_id': 'count',
                'quantity': 'sum',
                'total_amount': 'sum'
            }).reset_index()
            
            yearly_agg = yearly_agg.sort_values('year')
            
            return {
                'period': f'Last {years_back} years',
                'total_revenue': float(filtered_sales['total_amount'].sum()),
                'total_orders': int(len(filtered_sales)),
                'total_quantity': int(filtered_sales['quantity'].sum()),
                'avg_order_value': float(filtered_sales['total_amount'].mean()) if len(filtered_sales) > 0 else 0,
                'data': yearly_agg.to_dict('records')
            }
        except Exception as e:
            logger.error(f"Error in get_yearly_sales: {e}")
            raise
    
    def get_top_products(self, limit=10, metric='revenue'):
        """Get top products by revenue or quantity"""
        try:
            if metric == 'revenue':
                agg_col = 'total_amount'
            else:
                agg_col = 'quantity'
            
            # Aggregate by product
            product_sales = self.sales_df.groupby('item_id').agg({
                'total_amount': 'sum',
                'quantity': 'sum',
                'transaction_id': 'count'
            }).reset_index()
            
            # Merge with product info
            product_sales = product_sales.merge(
                self.products_df[['item_id', 'product_name']],
                on='item_id',
                how='left'
            )
            
            # Sort and limit
            product_sales = product_sales.sort_values(agg_col, ascending=False).head(limit)
            
            return product_sales.to_dict('records')
        except Exception as e:
            logger.error(f"Error in get_top_products: {e}")
            raise
    
    def get_product_sales(self, item_id):
        """Get sales for a specific product"""
        try:
            product_sales = self.sales_df[self.sales_df['item_id'] == item_id]
            
            if len(product_sales) == 0:
                return {'error': 'Product not found'}
            
            product_info = self.products_df[self.products_df['item_id'] == item_id]
            
            return {
                'item_id': item_id,
                'product_name': product_info['product_name'].iloc[0] if len(product_info) > 0 else 'Unknown',
                'total_revenue': float(product_sales['total_amount'].sum()),
                'total_quantity': int(product_sales['quantity'].sum()),
                'order_count': int(len(product_sales)),
                'avg_price': float(product_sales['total_amount'].mean())
            }
        except Exception as e:
            logger.error(f"Error in get_product_sales: {e}")
            raise
    
    def get_customer_info(self, customer_id):
        """Get customer information and purchasehistroy"""
        try:
            customer_sales = self.sales_df[self.sales_df['customer_id'] == customer_id]
            
            if len(customer_sales) == 0:
                return {'error': 'Customer not found'}
            
            customer_info = self.customers_df[self.customers_df['customer_id'] == customer_id]
            
            return {
                'customer_id': customer_id,
                'customer_name': customer_info['customer_name'].iloc[0] if len(customer_info) > 0 else 'Unknown',
                'gender': customer_info['gender'].iloc[0] if len(customer_info) > 0 else 'Unknown',
                'total_spent': float(customer_sales['total_amount'].sum()),
                'order_count': int(len(customer_sales)),
                'avg_order_value': float(customer_sales['total_amount'].mean())
            }
        except Exception as e:
            logger.error(f"Error in get_customer_info: {e}")
            raise
