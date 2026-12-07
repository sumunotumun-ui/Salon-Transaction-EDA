# Salon Transaction EDA & SQL Business Analysis

## Project Overview

This project analyses salon transaction data using Python, Pandas and SQLite. It focuses on understanding salon business performance through data cleaning, exploratory data analysis (EDA), SQL queries and automated reporting.

The project provides insights into service revenue, monthly revenue trends, average service prices and pricing patterns.

## Dataset

- 650 salon transactions
- 8 salon services
- Customer names
- Payment methods
- Stylist information
- Transaction dates, prices and quantities

## Tools and Technologies

- Python
- Pandas
- NumPy
- SQLite
- SQL
- Matplotlib
- Seaborn
- Jupyter Notebook
- Pytest

## Project Structure

```text
Salon-Transaction-EDA/
│
├── data/
│   ├── salon_transactions.csv
│   └── salon.db
│
├── notebooks/
│   └── salon_eda.ipynb
│
├── scripts/
│   ├── generate_data.py
│   ├── build_database.py
│   └── generate_report.py
│
├── sql/
│   └── queries.sql
│
├── reports/
│   └── pricing_insights_report.md
│
├── tests/
│   └── test_queries.py
│
├── requirements.txt
└── README.md
```

## Exploratory Data Analysis (EDA)

The dataset was loaded and cleaned using Pandas.

Three visualisations were created:

1. Total revenue by salon service.
2. Monthly salon revenue trends.
3. Relationship between service price and quantity.

## SQL Business Analysis – Pricing Insights

The project uses SQLite to store and analyse salon transactions.

Four SQL business questions were explored:

1. Which salon services generate the highest revenue?
2. What is the average price of each service?
3. How does revenue change month by month?
4. What is the relationship between service prices and quantities using a simple pricing proxy?

## Python Reporting

A Python script was developed to execute the SQL queries and automatically generate a Markdown report containing the business analysis results.

The generated report is saved in:

`reports/pricing_insights_report.md`

## How to Run the Project

Follow these steps to recreate the project from scratch.

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Generate the Dataset

```bash
python scripts/generate_data.py
```

### Step 3: Create the SQLite Database

```bash
python scripts/build_database.py
```

### Step 4: Generate the Pricing Insights Report

```bash
python scripts/generate_report.py
```

### Step 5: Run Automated Tests

```bash
python -m pytest -v
```

### Step 6: Explore the EDA Notebook

Open `notebooks/salon_eda.ipynb` using Jupyter Notebook or VS Code and run the notebook cells to explore the dataset and visualisations.

## Testing

**Important:** Before running the tests on a fresh clone, first complete Steps 2 and 3 in the How to Run section to generate the dataset and build the SQLite database. Then run `python -m pytest -v`.

Automated tests using Pytest were included to check the SQL query results and project functionality.

Run the tests using:

```bash
python -m pytest -v
```

## Key Outcomes

- Successfully created and analysed a salon transaction dataset.
- Performed data cleaning and exploratory analysis.
- Created an SQLite database containing salon transactions.
- Developed SQL queries to answer important business questions.
- Generated an automated Markdown pricing insights report.
- Added automated tests to check query correctness.

## Author

**Moses Nime**
