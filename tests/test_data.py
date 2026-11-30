import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "salon_transactions.csv"

def test_csv_has_at_least_500_rows():
    df = pd.read_csv(DATA_PATH)
    assert len(df) >= 500

def test_csv_has_required_columns():
    df = pd.read_csv(DATA_PATH)
    required_columns = {"date", "service", "price", "quantity"}
    assert required_columns.issubset(df.columns)