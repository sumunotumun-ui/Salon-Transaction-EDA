
import sqlite3
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
DB_PATH = ROOT_DIR / "data" / "salon.db"
SQL_PATH = ROOT_DIR / "sql" / "queries.sql"


def get_queries():
    sql_text = SQL_PATH.read_text(encoding="utf-8")
    return [
        statement.strip()
        for statement in sql_text.split(";")
        if "SELECT" in statement.upper()
    ]


def test_top_grossing_services():
    queries = get_queries()

    with sqlite3.connect(DB_PATH) as connection:
        results = connection.execute(queries[0]).fetchall()

    assert len(results) > 0
    assert all(row[1] > 0 for row in results)

    revenues = [row[1] for row in results]
    assert revenues == sorted(revenues, reverse=True)


def test_average_prices():
    queries = get_queries()

    with sqlite3.connect(DB_PATH) as connection:
        results = connection.execute(queries[1]).fetchall()

    assert len(results) > 0
    assert all(row[1] > 0 for row in results)


def test_monthly_revenue_matches_total():
    queries = get_queries()

    with sqlite3.connect(DB_PATH) as connection:
        monthly_results = connection.execute(queries[2]).fetchall()

        total_revenue = connection.execute(
            "SELECT SUM(price * quantity) FROM transactions"
        ).fetchone()[0]

    monthly_total = sum(row[1] for row in monthly_results)

    assert len(monthly_results) > 0
    assert abs(monthly_total - total_revenue) < 0.01
