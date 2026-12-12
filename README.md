# Glow Beauty Salon – Data Analysis & Interactive Pricing Dashboard

## 1. Project Overview

This project analyses 650 sample salon transactions using Python, Pandas, SQLite, SQL and Streamlit.

It combines Exploratory Data Analysis (EDA), SQL business analysis, automated reporting and an interactive pricing dashboard to explore salon performance and potential pricing changes.

The project aims to help users understand revenue trends, compare service performance and simulate how price adjustments could affect projected revenue.

## 2. Dataset

The project uses a sample dataset containing:

- 650 salon transactions.
- 8 salon services.
- Customer names.
- Payment methods.
- Stylist information.
- Transaction dates, prices and quantities.

## 3. Tools and Technologies

- Python
- Pandas and NumPy
- SQLite and SQL
- Streamlit
- Plotly
- Matplotlib and Seaborn
- Jupyter Notebook
- Pytest

## 4. Project Features

### 4.1 Exploratory Data Analysis (EDA)

The transaction dataset was cleaned and analysed using Pandas.

Three visualisations were created:

1. Revenue by salon service.
2. Monthly revenue trends.
3. Relationship between service price and quantity.

### 4.2 SQL Business Analysis

SQLite was used to store and analyse salon transactions.

Four key business questions were explored:

1. Which salon services generate the highest revenue?
2. What is the average price of each service?
3. How does revenue change month by month?
4. What patterns exist between service prices and quantities?

A Python reporting script automatically generates a Markdown report containing the SQL analysis results.

### 4.3 Interactive Streamlit Dashboard

An interactive dashboard was developed to explore salon performance and pricing scenarios.

Dashboard features include:

- Total revenue KPI.
- Average service price KPI.
- Historical monthly revenue line chart.
- Individual price adjustment sliders for all eight services.
- Exploratory elasticity estimates for each service.
- Projected revenue calculations.
- Historical versus projected revenue chart.
- Service-level projection results table.

### 4.4 Pricing and Elasticity Analysis

Exploratory price elasticity estimates were calculated using log-log regression of transaction quantity against price for each service.

The dashboard uses these estimates to simulate possible revenue changes when service prices are adjusted.

**Important limitation:** The calculated R-squared values are very low. Therefore, the elasticity estimates have limited predictive reliability. The dashboard presents scenario-based projections, not guaranteed business outcomes or proven customer behaviour.

## 5. Dashboard Demonstrations

The following videos demonstrate the interactive Streamlit dashboard and its pricing scenario exploration features.

**Video 1 – Dashboard Demonstration**

[Watch Dashboard Demonstration – Video 1](https://drive.google.com/file/d/1Or4aAEeKCmPxihkqjcvt9LIDPbG2BJ7D/view?usp=drive_link)

**Video 2 – Dashboard Demonstration**

[Watch Dashboard Demonstration – Video 2](https://drive.google.com/file/d/1Shx9J6VE3vpMJ98UQSEG_TlbaS299EUW/view?usp=drive_link)

These recordings provide a visual demonstration of the dashboard and its interactive functionality.

## 6. Live Streamlit Dashboard

The interactive dashboard is deployed using Streamlit Community Cloud.

**Live Dashboard:** [Insert your deployed Streamlit application URL here]

Users can access the application to explore salon performance, adjust service prices and examine projected revenue scenarios.

## 7. Project Structure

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

## 8. Installation and Usage

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Salon-Transaction-EDA
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run the Dashboard

Ensure that the SQLite database and elasticity CSV file are available in the `data` folder.

```bash
python -m streamlit run app.py
```

The dashboard will open in your browser.

### Step 4: Run Automated Tests

```bash
python -m pytest -v
```

### Step 5: Explore the EDA Notebook

Open `notebooks/salon_eda.ipynb` using Jupyter Notebook or VS Code.

## 9. Streamlit Cloud Deployment

The interactive dashboard was deployed using Streamlit Community Cloud.

Deployment process:

1. Push the project files to a GitHub repository.
2. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
3. Sign in using GitHub.
4. Select the salon project repository.
5. Select `app.py` as the main application file.
6. Deploy the application.
7. Access the dashboard using its public URL.

## 10. Testing

Pytest is used to verify important project functionality.

The automated tests cover:

- Handling a missing SQLite database.
- Checking numeric revenue projection calculations.
- Verifying that the elasticity CSV contains all eight salon services.
- SQL query correctness and database analysis.

Run the tests using:

```bash
python -m pytest -v
```

## 11. Key Outcomes

Through this project, the following outcomes were achieved:

- Created and analysed a realistic sample salon transaction dataset.
- Performed data cleaning and exploratory data analysis.
- Developed an SQLite database and SQL business queries.
- Generated automated pricing insights reports.
- Developed an interactive Streamlit dashboard.
- Implemented service-level price adjustment simulations.
- Calculated exploratory price elasticity estimates.
- Created automated tests for project functionality.
- Deployed the interactive dashboard for online access.

## 12. Author

**Moses Nime**

Data Analysis | Python | SQL | Interactive Dashboard Development
