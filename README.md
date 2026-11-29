# Salon Transaction EDA

## Project Overview
This project analyses salon transaction data using Python. It explores service revenue, monthly revenue trends, and the relationship between service prices and quantities.

## Dataset
- 650 salon transactions
- 8 salon services
- Customer names, payment methods, and stylists
- Transaction dates, prices, and quantities

## Tools and Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- Pytest

## Project Structure
- `data/` – Salon transaction CSV dataset
- `scripts/` – Data generation script
- `notebooks/` – Exploratory data analysis notebook
- `tests/` – Automated tests

## Visualisations
1. Total revenue by salon service
2. Monthly salon revenue trend
3. Service price vs quantity

## Testing
Run the following command to test the dataset:

```bash
python -m pytest -v
```

All 2 tests passed successfully.

## How to Run
1. Install the required packages using `pip install -r requirements.txt`.
2. Generate the dataset using `python scripts/generate_data.py`.
3. Open `notebooks/salon_eda.ipynb` in Jupyter or VS Code.
4. Run the notebook cells to explore the data.

## Author
Moses Nime