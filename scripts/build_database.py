
import sqlite3
from pathlib import Path
import pandas as pd

# Find the main project folder
ROOT_DIR = Path(__file__).resolve().parents[1]

# File locations
CSV_PATH = ROOT_DIR / "data" / "salon_transactions.csv"
DB_PATH = ROOT_DIR / "data" / "salon.db"

# Load the CSV file
df = pd.read_csv(CSV_PATH)

# Clean and prepare the data types
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

df = df.dropna(subset=["date", "service", "price", "quantity"])

df["date"] = df["date"].dt.strftime("%Y-%m-%d")
df["quantity"] = df["quantity"].astype(int)

# Create the SQLite database
with sqlite3.connect(DB_PATH) as connection:
    df.to_sql(
        "transactions",
        connection,
        if_exists="replace",
        index=False,
        dtype={
            "date": "TEXT",
            "service": "TEXT",
            "price": "REAL",
            "quantity": "INTEGER",
            "customer_name": "TEXT",
            "payment_method": "TEXT",
            "stylist": "TEXT"
        }
    )

print("Database created successfully!")
print(f"Database location: {DB_PATH}")
print(f"Transactions saved: {len(df)}")
