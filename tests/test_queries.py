
import sqlite3
import re
from pathlib import Path

import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[1]
DB_PATH = ROOT_DIR / "data" / "salon.db"
SQL_PATH = ROOT_DIR / "sql" / "queries.sql"
CSV_PATH = ROOT_DIR / "data" / "salon_transactions.csv"

def get_queries():
    sql_text = SQL_PATH.read_text(encoding="utf-8")

    parts = re.split(
        r"(?m)^-- name:\s*(\w+)\s*$",
        sql_text
    )

    queries = {}

    for i in range(1, len(parts), 2):
        name = parts[i].strip()
        statement = parts[i + 1].strip().rstrip(";").strip()
        queries[name] = statement

    return queries

#dont touch the return or other

def test_top_grossing_services():
    queries = get_queries()

    with sqlite3.connect(DB_PATH) as connection:
        results = connection.execute(
            queries["top_grossing_services"]
        ).fetchall()

    assert len(results) > 0
    assert all(row[1] > 0 for row in results)

    revenues = [row[1] for row in results]
    assert revenues == sorted(revenues, reverse=True)

def test_average_prices():
    queries = get_queries()

    with sqlite3.connect(DB_PATH) as connection:
        results = connection.execute(
            queries["average_prices"]
        ).fetchall()

    assert len(results) > 0
    assert all(row[1] > 0 for row in results)

def test_monthly_revenue_matches_total():
    queries = get_queries()

    with sqlite3.connect(DB_PATH) as connection:
        monthly_results = connection.execute(
            queries["monthly_revenue"]
        ).fetchall()

        total_revenue = connection.execute(
            "SELECT SUM(price * quantity) FROM transactions"
        ).fetchone()[0]

    monthly_total = sum(row[1] for row in monthly_results)

    assert len(monthly_results) > 0
    assert abs(monthly_total - total_revenue) < 0.01

def test_average_price_matches_csv():
    queries = get_queries()

    # Calculate the expected average directly from the original CSV.
    df = pd.read_csv(CSV_PATH)

    expected_average = round(
        df.loc[df["service"] == "Haircut", "price"].mean(),
        2
    )

    # Compare it with the SQL result.
    with sqlite3.connect(DB_PATH) as connection:
        results = connection.execute(
            queries["average_prices"]
        ).fetchall()

    sql_averages = {
        row[0]: row[1] for row in results
    }

    assert "Haircut" in sql_averages
    assert abs(
        sql_averages["Haircut"] - expected_average
    ) < 0.01