import pandas as pd
import streamlit as st
import plotly.express as px

# Page setup
st.set_page_config(
    page_title="VendorOps Dashboard",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("VendorOps: Supplier Performance Dashboard for Scalable Fintech Operations")
st.write(
    "A simple operations dashboard for monitoring critical fintech suppliers, "
    "tracking SLA performance, cost, incidents, response time, and recommended actions."
)

# Load the data
df = pd.read_csv("vendor_data.csv")

# Calculate performance scores

# SLA score: already out of 100
df["sla_score"] = df["sla_compliance"]

# Cost efficiency score:
# Lower cost gets a higher score
max_cost = df["monthly_cost"].max()
df["cost_efficiency_score"] = 100 - ((df["monthly_cost"] / max_cost) * 100)
df["cost_efficiency_score"] = df["cost_efficiency_score"] + 50
df["cost_efficiency_score"] = df["cost_efficiency_score"].clip(upper=100)

# Response score:
# Faster response time gets a higher score
max_response_time = df["response_time_hours"].max()
df["response_score"] = 100 - ((df["response_time_hours"] / max_response_time) * 100)
df["response_score"] = df["response_score"].clip(lower=0)

# Incident score:
# Fewer incidents gets a higher score
max_incidents = df["incidents"].max()
df["incident_score"] = 100 - ((df["incidents"] / max_incidents) * 100)
df["incident_score"] = df["incident_score"].clip(lower=0)

# Customer impact score:
# Convert from 1-10 scale to 1-100 scale
df["customer_impact_score_100"] = df["customer_impact_score"] * 10

# Overall score
df["overall_score"] = (
    df["sla_score"] * 0.35
    + df["cost_efficiency_score"] * 0.15
    + df["response_score"] * 0.20
    + df["incident_score"] * 0.15
    + df["customer_impact_score_100"] * 0.15
)

df["overall_score"] = df["overall_score"].round(1)

# Recommended action
def recommend_action(score):
    if score >= 85:
        return "Renew"
    elif score >= 70:
        return "Monitor"
    elif score >= 55:
        return "Renegotiate"
    else:
        return "Replace"

df["recommended_action"] = df["overall_score"].apply(recommend_action)

# Risk level
def risk_level(score):
    if score >= 85:
        return "Low"
    elif score >= 70:
        return "Medium"
    elif score >= 55:
        return "High"
    else:
        return "Critical"

df["risk_level"] = df["overall_score"].apply(risk_level)

# Sidebar filters
st.sidebar.header("Filters")

selected_category = st.sidebar.selectbox(
    "Select vendor category",
    ["All"] + sorted(df["category"].unique())
)

if selected_category != "All":
    filtered_df = df[df["category"] == selected_category]
else:
    filtered_df = df

# Executive summary
st.header("Executive Summary")

total_cost = filtered_df["monthly_cost"].sum()
average_score = filtered_df["overall_score"].mean()
vendors_breaching_sla = filtered_df[filtered_df["sla_compliance"] < 90].shape[0]
highest_risk_vendor = filtered_df.sort_values("overall_score").iloc[0]["vendor"]

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Monthly Cost", f"€{total_cost:,.0f}")
col2.metric("Average Vendor Score", f"{average_score:.1f}/100")
col3.metric("Vendors Below 90% SLA", vendors_breaching_sla)
col4.metric("Highest Risk Vendor", highest_risk_vendor)

# Vendor scorecard
st.header("Vendor Scorecard")

scorecard = filtered_df[
    [
        "vendor",
        "category",
        "monthly_cost",
        "sla_compliance",
        "response_time_hours",
        "incidents",
        "customer_impact_score",
        "overall_score",
        "risk_level",
        "recommended_action"
    ]
].sort_values("overall_score", ascending=False)

st.dataframe(scorecard, use_container_width=True)

# Charts
st.header("Performance Visualisations")

col1, col2 = st.columns(2)

with col1:
    fig_score = px.bar(
        filtered_df.sort_values("overall_score", ascending=True),
        x="overall_score",
        y="vendor",
        orientation="h",
        title="Overall Vendor Performance Score",
        labels={"overall_score": "Overall Score", "vendor": "Vendor"}
    )
    st.plotly_chart(fig_score, use_container_width=True)

with col2:
    fig_cost = px.scatter(
        filtered_df,
        x="monthly_cost",
        y="overall_score",
        size="customer_impact_score",
        hover_name="vendor",
        color="recommended_action",
        title="Cost vs Performance",
        labels={
            "monthly_cost": "Monthly Cost",
            "overall_score": "Overall Score"
        }
    )
    st.plotly_chart(fig_cost, use_container_width=True)

# SLA and incident chart
col3, col4 = st.columns(2)

with col3:
    fig_sla = px.bar(
        filtered_df,
        x="vendor",
        y="sla_compliance",
        title="SLA Compliance by Vendor",
        labels={"sla_compliance": "SLA Compliance %", "vendor": "Vendor"}
    )
    st.plotly_chart(fig_sla, use_container_width=True)

with col4:
    fig_incidents = px.bar(
        filtered_df,
        x="vendor",
        y="incidents",
        title="Monthly Incidents by Vendor",
        labels={"incidents": "Number of Incidents", "vendor": "Vendor"}
    )
    st.plotly_chart(fig_incidents, use_container_width=True)

# Recommendations section
st.header("Operational Recommendations")

for index, row in filtered_df.sort_values("overall_score").iterrows():
    vendor = row["vendor"]
    score = row["overall_score"]
    action = row["recommended_action"]
    risk = row["risk_level"]

    if action == "Renew":
        st.success(f"{vendor}: {action} — strong performance with a score of {score}/100. Risk level: {risk}.")
    elif action == "Monitor":
        st.info(f"{vendor}: {action} — acceptable performance, but should be reviewed regularly. Score: {score}/100. Risk level: {risk}.")
    elif action == "Renegotiate":
        st.warning(f"{vendor}: {action} — underperformance or poor value detected. Score: {score}/100. Risk level: {risk}.")
    else:
        st.error(f"{vendor}: {action} — critical performance risk. Score: {score}/100. Risk level: {risk}.")

# Methodology
st.header("Scoring Methodology")

st.header("Business Context")

st.write(
    """
    In a high-growth fintech environment, supplier performance can directly affect customer experience, operational resilience, and cost efficiency.

    This dashboard is designed to help an operations manager answer questions such as:

    - Which vendors are creating the most operational risk?
    - Which suppliers are breaching SLA expectations?
    - Are high-cost vendors delivering enough value?
    - Which relationships should be renewed, monitored, renegotiated, or replaced?

    The project demonstrates how Python can be used to turn operational data into practical business decisions.
    """
)