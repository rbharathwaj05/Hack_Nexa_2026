"""
Generate synthetic customer data with Indian names and gender information
"""

import pandas as pd
import random
import os

def generate_customers(output_csv: str, num_customers: int = 1000):
    """Generate customer dataset with authentic Indian names"""
    
    print(f"Generating {num_customers} customers...")
    
    # Indian names
    male_first_names = [
        'Rahul', 'Amit', 'Vijay', 'Raj', 'Arjun', 'Rohan', 'Karan',
        'Aditya', 'Sanjay', 'Ravi', 'Suresh', 'Manoj', 'Deepak',
        'Ankit', 'Nikhil', 'Varun', 'Abhishek', 'Harsh', 'Vishal',
        'Akash', 'Gaurav', 'Mohit', 'Naveen', 'Pranav', 'Siddharth',
        'Tarun', 'Uday', 'Vivek', 'Yash', 'Ashish', 'Dhruv'
    ]
    
    female_first_names = [
        'Priya', 'Anjali', 'Sneha', 'Kavya', 'Riya', 'Pooja', 'Neha',
        'Divya', 'Shreya', 'Ananya', 'Simran', 'Isha', 'Meera',
        'Sakshi', 'Nisha', 'Tanvi', 'Aditi', 'Swati', 'Kritika',
        'Aisha', 'Diya', 'Jaya', 'Kiara', 'Lakshmi', 'Maya',
        'Nandini', 'Pallavi', 'Radhika', 'Sanya', 'Tara', 'Vani'
    ]
    
    last_names = [
        'Sharma', 'Verma', 'Kumar', 'Singh', 'Patel', 'Gupta', 'Reddy',
        'Joshi', 'Mehta', 'Nair', 'Iyer', 'Rao', 'Desai', 'Shah',
        'Agarwal', 'Malhotra', 'Chopra', 'Kapoor', 'Bansal', 'Jain',
        'Mishra', 'Pandey', 'Saxena', 'Sinha', 'Bhatia', 'Khanna'
    ]
    
    cities = [
        'Mumbai', 'Delhi', 'Bangalore', 'Hyderabad', 'Chennai',
        'Kolkata', 'Pune', 'Ahmedabad', 'Jaipur', 'Lucknow',
        'Surat', 'Kanpur', 'Nagpur', 'Indore', 'Thane'
    ]
    
    customers = []
    
    for i in range(num_customers):
        gender = random.choice(['Male', 'Female'])
        
        if gender == 'Male':
            first_name = random.choice(male_first_names)
        else:
            first_name = random.choice(female_first_names)
        
        last_name = random.choice(last_names)
        full_name = f"{first_name} {last_name}"
        
        # Generate registration date (last 3 years)
        year = random.randint(2022, 2025)
        month = random.randint(1, 12)
        day = random.randint(1, 28)
        
        customer = {
            'customer_id': f'CUST{i:04d}',
            'customer_name': full_name,
            'gender': gender,
            'email': f"{first_name.lower()}.{last_name.lower()}{i}@example.com",
            'phone': f"+91{random.randint(7000000000, 9999999999)}",
            'city': random.choice(cities),
            'registration_date': f"{year}-{month:02d}-{day:02d}"
        }
        
        customers.append(customer)
        
        if (i + 1) % 200 == 0:
            print(f"Generated {i + 1}/{num_customers} customers...")
    
    # Create DataFrame
    customers_df = pd.DataFrame(customers)
    
    # Save to CSV
    print(f"Saving to {output_csv}...")
    customers_df.to_csv(output_csv, index=False)
    
    print(f"\n✅ Successfully generated {num_customers} customers!")
    print(f"\nGender Distribution:")
    print(customers_df['gender'].value_counts())
    print(f"\nCity Distribution (Top 5):")
    print(customers_df['city'].value_counts().head())
    
    return customers_df

if __name__ == "__main__":
    # Paths
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_csv = os.path.join(base_dir, "ecommerce", "customers.csv")
    
    # Generate data
    generate_customers(output_csv, num_customers=1000)
    
    print("\n✅ Customer data generation complete!")
