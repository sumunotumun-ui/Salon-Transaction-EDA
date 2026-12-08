Step 1: Replace your entire README.md
:::writing{variant="document" id="62841"}
# Glow Beauty Salon – Data Analysis & Interactive Pricing Dashboard

## Project Overview

This project analyses 650 sample salon transactions using Python, Pandas, SQLite and Streamlit.

It combines exploratory data analysis (EDA), SQL business analysis, automated reporting and an interactive dashboard to explore salon performance and potential pricing changes.

The project helps users understand revenue trends, compare service performance and simulate how price adjustments could affect projected revenue.

## Dataset

- 650 salon transactions
- 8 salon services
- Customer names
- Payment methods
- Stylist information
- Transaction dates, prices and quantities

## Tools and Technologies

- Python
- Pandas and NumPy
- SQLite and SQL
- Streamlit
- Plotly
- Matplotlib and Seaborn
- Jupyter Notebook
- Pytest

## Project Features

### 1. Exploratory Data Analysis (EDA)

The transaction dataset was cleaned and analysed using Pandas.

Three visualisations were created:

1. Revenue by salon service.
2. Monthly revenue trends.
3. Relationship between service price and quantity.

### 2. SQL Business Analysis

SQLite was used to store and analyse salon transactions.

Four business questions were explored:

1. Which salon services generate the highest revenue?
2. What is the average price of each service?
3. How does revenue change month by month?
4. What patterns exist between service prices and quantities?

A Python reporting script automatically generates a Markdown report containing the SQL analysis results.

### 3. Interactive Streamlit Dashboard

An interactive dashboard was developed to help explore salon performance and pricing scenarios.

Dashboard features include:

- Total revenue KPI.
- Average service price KPI.
- Historical monthly revenue line chart.
- Individual price adjustment sliders for all eight services.
- Exploratory elasticity estimates for each service.
- Projected revenue calculations.
- Historical versus projected revenue chart.
- Service-level projection results table.

### 4. Pricing and Elasticity Analysis

Exploratory price elasticity estimates were calculated using a log-log regression of transaction quantity against price for each service.

The dashboard uses these estimates to simulate possible revenue changes when service prices are adjusted.

**Important limitation:** The calculated R-squared values are very low. Therefore, the elasticity estimates have limited predictive reliability. The dashboard presents scenario-based projections, not guaranteed business outcomes or proven customer behaviour.

## Project Structure

```text
Salon-Transaction-EDA/
│
├── app.py
├── utils.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── salon_transactions.csv
│   ├── salon.db
│   └── service_elasticity.csv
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
└── tests/
    ├── test_queries.py
    └── test_utils.py
```

## Installation and Usage

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Salon-Transaction-EDA
```

### Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run the dashboard

Ensure that the SQLite database and elasticity CSV file are available in the `data` folder.

```bash
python -m streamlit run app.py
```

The dashboard will open in your browser.

### Step 4: Run automated tests

```bash
python -m pytest -v
```

### Step 5: Explore the EDA notebook

Open `notebooks/salon_eda.ipynb` using Jupyter Notebook or VS Code.

## Streamlit Cloud Deployment

The interactive dashboard can be deployed using Streamlit Community Cloud.

1. Push the project files to a public GitHub repository.
2. Visit https://share.streamlit.io/
3. Sign in using GitHub.
4. Select the salon project repository.
5. Select `app.py` as the main file.
6. Deploy the application.
7. Add the generated public dashboard URL below.

**Live Dashboard:** [Add your deployed Streamlit URL here]

## Testing

Pytest is used to verify important project functionality.

Current dashboard tests cover:

- Handling a missing SQLite database.
- Checking numeric revenue projection calculations.
- Verifying that the elasticity CSV contains all eight salon services.

Run tests using:

```bash
python -m pytest -v
```

## Key Outcomes

- Created and analysed a realistic sample salon transaction dataset.
- Performed data cleaning and exploratory data analysis.
- Built an SQLite database and SQL business queries.
- Generated automated pricing insights reports.
- Developed an interactive Streamlit dashboard.
- Implemented service-level price adjustment simulations.
- Added exploratory elasticity calculations.
- Created automated tests for dashboard utilities.

## Author

**Moses Nime**