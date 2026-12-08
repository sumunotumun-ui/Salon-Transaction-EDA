
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

from utils import load_data, calculate_projection

# Page configuration
st.set_page_config(
    page_title="Glow Beauty Salon Analytics",
    page_icon="💇",
    layout="wide"
)

# Dashboard title
st.title("Glow Beauty Salon")
st.subheader("Pricing Analysis & Revenue Projection")

st.write(
    "Explore salon performance and see how price adjustments "
    "could affect projected revenue."
)

# Load database
DB_PATH = Path(__file__).parent / "data" / "salon.db"

try:
    df = load_data(DB_PATH)
except Exception as error:
    st.error(f"Database loading failed: {error}")
    st.stop()

# Prepare data
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

df = df.dropna(subset=["date", "price", "quantity", "service"])

df["revenue"] = df["price"] * df["quantity"]

# KPI calculations
total_revenue = df["revenue"].sum()
average_price = df["price"].mean()

st.divider()
st.subheader("Business Performance")

col1, col2 = st.columns(2)

col1.metric(
    "Total Revenue",
    f"₹{total_revenue:,.2f}"
)

col2.metric(
    "Average Service Price",
    f"₹{average_price:,.2f}"
)

# Historical monthly revenue
st.divider()
st.subheader("Historical Monthly Revenue")

monthly_revenue = (
    df.set_index("date")
    .resample("ME")["revenue"]
    .sum()
    .reset_index()
)

fig = px.line(
    monthly_revenue,
    x="date",
    y="revenue",
    markers=True,
    title="Monthly Revenue Trend",
    labels={
        "date": "Month",
        "revenue": "Revenue (₹)"
    }
)

st.plotly_chart(fig, use_container_width=True)

# Price adjustment section
st.divider()
st.subheader("Price Adjustment Simulator")

st.write(
    "Adjust individual service prices using the sliders "
    "to see the estimated revenue impact."
)

# Load exploratory elasticity estimates
elasticity_path = Path(__file__).parent / "data" / "service_elasticity.csv"

elasticity_df = pd.read_csv(elasticity_path)

elasticity_lookup = dict(zip(
    elasticity_df["Service"],
    elasticity_df["Estimated Elasticity"]
))

st.info(
    "Projections use exploratory elasticity estimates calculated "
    "from historical price and quantity data. The R-squared values "
    "are very low, so these estimates should not be treated as "
    "reliable predictions of customer behaviour."
)

services = sorted(df["service"].unique())

projected_results = []

for service in services:

    service_data = df[df["service"] == service]

    historical_revenue = service_data["revenue"].sum()
    elasticity = elasticity_lookup.get(service, -0.5)
    st.markdown(f"**{service}**")

    multiplier = st.slider(
        f"Price multiplier for {service}",
        min_value=0.80,
        max_value=1.30,
        value=1.00,
        step=0.05,
        key=f"slider_{service}"
    )

    projected_revenue = calculate_projection(
        historical_revenue,
        multiplier,
        elasticity
    )

    projected_results.append({
        "Service": service,
        "Estimated Elasticity": elasticity,
        "Historical Revenue": historical_revenue,
        "Projected Revenue": projected_revenue,
        "Price Change": f"{(multiplier - 1) * 100:.0f}%"
    })
# Calculate total projection
projected_total = sum(
    item["Projected Revenue"] for item in projected_results
)

st.divider()
st.subheader("Projected Revenue Results")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Historical Revenue",
    f"₹{total_revenue:,.2f}"
)

col2.metric(
    "Projected Revenue",
    f"₹{projected_total:,.2f}"
)

col3.metric(
    "Estimated Revenue Change",
    f"₹{projected_total - total_revenue:,.2f}"
)

# Projected revenue chart
results_df = pd.DataFrame(projected_results)

chart_df = results_df.melt(
    id_vars="Service",
    value_vars=["Historical Revenue", "Projected Revenue"],
    var_name="Revenue Type",
    value_name="Revenue"
)

fig2 = px.bar(
    chart_df,
    x="Service",
    y="Revenue",
    color="Revenue Type",
    barmode="group",
    title="Historical vs Projected Revenue",
    labels={"Revenue": "Revenue (₹)"}
)

st.plotly_chart(fig2, use_container_width=True)

# Results table
st.subheader("Service-Level Projection Details")

st.dataframe(
    results_df,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Note: Projections use exploratory elasticity estimates "
    "calculated from the sample dataset. Low R-squared values "
    "mean these estimates have limited predictive reliability. "
    "Results are scenario estimates, not guaranteed outcomes."
)