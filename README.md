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

## SQL Business Analysis – Pricing Insights

This project uses SQLite and Python to analyse salon transaction data and generate a pricing insights report.

### Features
- Stores salon transactions in an SQLite database.
- Identifies the top-grossing salon services.
- Calculates average prices for each service.
- Analyses monthly revenue.
- Compares average prices and quantities using a simple price-and-quantity proxy.
- Generates a Markdown report.
- Includes automated SQL query tests using pytest.

### Project Files
- `sql/queries.sql` – Contains the four SQL queries.
- `scripts/build_database.py` – Creates the SQLite database from the CSV file.
- `scripts/generate_report.py` – Runs the SQL queries and generates the report.
- `data/salon.db` – SQLite database.
- `reports/pricing_insights_report.md` – Generated pricing insights report.
- `tests/test_queries.py` – Tests SQL query results.

### How to Run

**1. Install dependencies:**

```bash
pip install -r requirements.txt
```

**2. Create the SQLite database:**

```bash
python scripts/build_database.py
```

**3. Generate the pricing insights report:**

```bash
python scripts/generate_report.py
```

**4. Run the tests:**

```bash
python -m pytest -v
```

### Test Results
All three SQL query tests passed successfully.

### Report
The generated report is available at:

`reports/pricing_insights_report.md`