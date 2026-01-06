"""
Customer Dataset Service
Creates and manages customer dataset with male/female names based on product data
"""

import os
import csv
import random
from typing import Dict, List, Optional
from datetime import datetime

# Customer dataset
CUSTOMER_DATASET = []

# Indian names (male and female)
MALE_NAMES = [
    "Arjun", "Rajesh", "Kumar", "Vikram", "Rahul", "Amit", "Suresh", "Manish",
    "Rohit", "Sandeep", "Akshay", "Nikhil", "Prateek", "Ankit", "Vishal",
    "Aditya", "Harsh", "Karan", "Abhishek", "Mohit", "Sachin", "Gaurav",
    "Varun", "Kunal", "Piyush", "Ravi", "Sunil", "Deepak", "Anil", "Ajay"
]

FEMALE_NAMES = [
    "Priya", "Anita", "Kavita", "Meera", "Sneha", "Neha", "Divya", "Pooja",
    "Radha", "Anjali", "Shruti", "Swati", "Jyoti", "Kiran", "Preeti",
    "Ritu", "Rashmi", "Sonia", "Manisha", "Deepika", "Aishwarya", "Kavya",
    "Aditi", "Isha", "Tanvi", "Riya", "Shreya", "Aarohi", "Ananya", "Sanya"
]

SURNAMES = [
    "Sharma", "Patel", "Singh", "Kumar", "Gupta", "Verma", "Yadav", "Shah",
    "Desai", "Joshi", "Mehta", "Malhotra", "Agarwal", "Reddy", "Nair",
    "Menon", "Iyer", "Pillai", "Kapoor", "Khanna", "Arora", "Saxena",
    "Bansal", "Goyal", "Tiwari", "Dubey", "Mishra", "Pandey", "Chauhan", "Rao"
]


def generate_customer_dataset(num_customers: int = 1000) -> List[Dict]:
    """Generate customer dataset with male and female names."""
    global CUSTOMER_DATASET
    
    if CUSTOMER_DATASET:
        return CUSTOMER_DATASET
    
    # Load products to get some context
    csv_path = os.path.join(
        os.path.dirname(__file__), "..", "..", "ecommerce", "ecom_product_data.csv"
    )
    
    products = []
    if os.path.exists(csv_path):
        try:
            with open(csv_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                products = list(reader)[:100]  # Get first 100 products for context
        except Exception as e:
            print(f"Error loading products for customer dataset: {e}")
    
    customers = []
    
    for i in range(num_customers):
        # Randomly assign gender
        is_female = random.choice([True, False])
        first_name = random.choice(FEMALE_NAMES if is_female else MALE_NAMES)
        last_name = random.choice(SURNAMES)
        
        # Generate customer ID
        customer_id = f"CUST{random.randint(10000, 99999)}"
        
        # Generate email
        email = f"{first_name.lower()}.{last_name.lower()}@email.com"
        
        # Generate phone (Indian format)
        phone = f"+91{random.randint(7000000000, 9999999999)}"
        
        # Generate address
        cities = ["Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]
        city = random.choice(cities)
        address = f"{random.randint(1, 999)}, {city}, India"
        
        # Assign some products as purchase history
        purchased_products = []
        if products:
            num_purchases = random.randint(0, min(10, len(products)))
            selected_products = random.sample(products, num_purchases)
            for prod in selected_products:
                purchased_products.append({
                    "item_id": prod.get("item_id", ""),
                    "item_name": prod.get("item_name", ""),
                    "purchase_date": (datetime.now() - timedelta(days=random.randint(1, 365))).isoformat()
                })
        
        customer = {
            "customer_id": customer_id,
            "first_name": first_name,
            "last_name": last_name,
            "full_name": f"{first_name} {last_name}",
            "gender": "Female" if is_female else "Male",
            "email": email,
            "phone": phone,
            "address": address,
            "city": city,
            "country": "India",
            "registration_date": (datetime.now() - timedelta(days=random.randint(30, 1095))).isoformat(),
            "purchased_products": purchased_products,
            "total_purchases": len(purchased_products)
        }
        
        customers.append(customer)
    
    CUSTOMER_DATASET = customers
    print(f"Generated {len(customers)} customers in dataset")
    return customers


def get_customer_by_id(customer_id: str) -> Optional[Dict]:
    """Get customer by ID."""
    if not CUSTOMER_DATASET:
        generate_customer_dataset()
    
    for customer in CUSTOMER_DATASET:
        if customer["customer_id"] == customer_id:
            return customer
    return None


def get_customer_gender(customer_id: str) -> Optional[str]:
    """Get customer gender (for addressing as Sir/Mam)."""
    customer = get_customer_by_id(customer_id)
    if customer:
        return customer["gender"]
    return None


def get_all_customers(limit: int = 100) -> List[Dict]:
    """Get all customers (limited)."""
    if not CUSTOMER_DATASET:
        generate_customer_dataset()
    
    return CUSTOMER_DATASET[:limit]


def search_customers(query: str, limit: int = 10) -> List[Dict]:
    """Search customers by name or ID."""
    if not CUSTOMER_DATASET:
        generate_customer_dataset()
    
    query_lower = query.lower()
    results = []
    
    for customer in CUSTOMER_DATASET:
        if (query_lower in customer["customer_id"].lower() or 
            query_lower in customer["full_name"].lower() or
            query_lower in customer["email"].lower()):
            results.append(customer)
            if len(results) >= limit:
                break
    
    return results


# Import timedelta
from datetime import timedelta

# Initialize dataset on import
generate_customer_dataset()
