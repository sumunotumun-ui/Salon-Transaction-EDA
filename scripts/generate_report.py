
import sqlite3
from pathlib import Path

# Find project folders
ROOT_DIR = Path(__file__).resolve().parents[1]
DB_PATH = ROOT_DIR / "data" / "salon.db"
SQL_PATH = ROOT_DIR / "sql" / "queries.sql"
REPORT_DIR = ROOT_DIR / "reports"
REPORT_PATH = REPORT_DIR / "pricing_insights_report.md"


def make_markdown_table(columns, rows):
    """Convert query results into a Markdown table."""
    lines = [
        "| " + " | ".join(columns) + " |",
        "| " + " | ".join(["---"] * len(columns)) + " |"
    ]

    for row in rows:
        lines.append("| " + " | ".join(str(value) for value in row) + " |")

    return "\n".join(lines)


# Read the SQL queries
sql_text = SQL_PATH.read_text(encoding="utf-8")
queries = [
    statement.strip()
    for statement in sql_text.split(";")
    if "SELECT" in statement.upper()
]

if len(queries) != 4:
    raise ValueError(
        f"Expected 4 SQL queries, but found {len(queries)}."
    )

# Run queries and collect results
with sqlite3.connect(DB_PATH) as connection:
    results = []

    for query in queries:
        cursor = connection.execute(query)
        rows = cursor.fetchall()
        columns = [description[0] for description in cursor.description]
        results.append((columns, rows))

# Build the report
report = "# Pricing Insights Report\n\n"
report += "This report analyses salon transactions using SQL.\n\n"

section_titles = [
    "## 1. Top-Grossing Services",
    "## 2. Average Price per Service",
    "## 3. Monthly Revenue",
    "## 4. Price and Quantity Proxy"
]

for title, (columns, rows) in zip(section_titles, results):
    report += title + "\n\n"
    report += make_markdown_table(columns, rows) + "\n\n"

# Add a simple elasticity explanation
report += (
    "## Brief Insight\n\n"
    "The final table compares average service prices with average "
    "quantities. It is a simple price-and-quantity proxy, not a true "
    "price elasticity calculation. More detailed data showing how "
    "customer demand changes as prices change would be needed to "
    "measure actual price elasticity.\n"
)

# Save the report
REPORT_DIR.mkdir(exist_ok=True)
REPORT_PATH.write_text(report, encoding="utf-8")

print("Pricing insights report created successfully!")
print(f"Report location: {REPORT_PATH}")
