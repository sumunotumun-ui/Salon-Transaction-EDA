import pytest
import pandas as pd
from pathlib import Path

from utils import load_data, calculate_projection

def test_load_data_missing_database():
    with pytest.raises(FileNotFoundError, match="Database file not found"):
        load_data("missing_database.db")

def test_calculate_projection_returns_numeric_value():
    result = calculate_projection(
        historical_revenue=10000,
        price_multiplier=1.10,
        elasticity=-0.5
    )

    assert isinstance(result, float)
    assert result > 0

def test_elasticity_file_contains_all_services():
    file_path = Path("data/service_elasticity.csv")

    elasticity_df = pd.read_csv(file_path)

    assert len(elasticity_df) == 8
    assert "Service" in elasticity_df.columns
    assert "Estimated Elasticity" in elasticity_df.columns