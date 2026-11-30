scripts/generate_data.py

import pandas as pd
import numpy as np
from faker import Faker
from pathlib import Path

# Initialize Faker and random generator
fake = Faker()
np.random.seed(42)

# Number of salon transactions
NUM_RECORDS = 650

# Salon services and their prices (INR)
services = {
    "Haircut": 300,
    "Hair Coloring": 1200,
    "Hair Spa": 800,
    "Manicure": 400,
    "Pedicure": 500,
    "Facial": 1000,
    "Waxing": 600,
    "Hair Styling": 700
}

# Generate transaction data
data = []

for _ in range(NUM_RECORDS):
    service = np.random.choice(list(services.keys()))
    
    price = services[service] + np.random.randint(-50, 101)
    quantity = np.random.randint(1, 4)
    
    transaction = {
        "date": fake.date_between(
            start_date="-1y",
            end_date="today"
        ),
        "service": service,
        "price": max(price, 100),
        "quantity": quantity,
        "customer_name": fake.first_name(),
        "payment_method": np.random.choice(
            ["Cash", "Card", "UPI"]
        ),
        "stylist": fake.first_name()
    }

    data.append(transaction)

# Create DataFrame
df = pd.DataFrame(data)

# Save CSV inside the data folder
project_root = Path(__file__).resolve().parent.parent
output_path = project_root / "data" / "salon_transactions.csv"

df.to_csv(output_path, index=False)

print("Salon transaction data generated successfully!")
print(f"Total transactions: {len(df)}")
print(f"Saved to: {output_path}")
print(df.head())
