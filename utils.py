
import sqlite3
from pathlib import Path

import pandas as pd

def load_data(db_path="data/salon.db"):
    """Load salon transactions from SQLite."""

    db_file = Path(db_path)

    if not db_file.is_file():
        raise FileNotFoundError(
            f"Database file not found: {db_file}"
        )

    try:
        with sqlite3.connect(db_file) as connection:
            df = pd.read_sql_query(
                "SELECT * FROM transactions",
                connection
            )

        if df.empty:
            raise ValueError(
                "The salon database contains no transactions."
            )

        return df

    except (sqlite3.Error, pd.errors.DatabaseError) as error:
        raise RuntimeError(
            f"Could not load salon database: {error}"
        ) from error

def calculate_projection(
    historical_revenue,
    price_multiplier,
    elasticity
):
    """Calculate projected revenue after a price adjustment."""

    projected_revenue = (
        historical_revenue *
        (price_multiplier ** (1 + elasticity))
    )

    return float(projected_revenue)