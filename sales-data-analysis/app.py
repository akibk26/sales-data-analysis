import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(page_title="Sales Data Dashboard", layout="wide")

st.title("📊 Sales Data Dashboard")
st.markdown("Upload your sales CSV with columns like **Date, Product, Region, Category, Sales**")

# -------------------------------
# File Upload
# -------------------------------
uploaded_file = st.file_uploader("📂 Upload Sales Data", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

    # -------------------------------
    # Sidebar Filters
    # -------------------------------
    st.sidebar.header("🔎 Filters")

    # Category filter
    if "Category" in df.columns:
        category_filter = st.sidebar.multiselect("Select Category", options=df["Category"].unique())
        if category_filter:
            df = df[df["Category"].isin(category_filter)]

    # Region filter
    if "Region" in df.columns:
        region_filter = st.sidebar.multiselect("Select Region", options=df["Region"].unique())
        if region_filter:
            df = df[df["Region"].isin(region_filter)]

    # -------------------------------
    # Special Buttons (Right Click Style)
    # -------------------------------
    st.sidebar.header("⚡ Quick Views")

    if st.sidebar.button("Show Only Weekends"):
        df = df[df['Date'].dt.dayofweek >= 5]  # 5=Saturday, 6=Sunday

    if st.sidebar.button("Show Only Holidays"):
        # Example: hard-coded holidays (you can expand this list)
        holidays = pd.to_datetime(["2023-12-25", "2024-01-01", "2024-07-04"])
        df = df[df['Date'].isin(holidays)]

    if st.sidebar.button("Sales Forecast (30 Days)"):
        # Simple Forecast: using average daily sales
        daily_sales = df.groupby("Date")["Sales"].sum().reset_index()
        avg_sales = daily_sales["Sales"].mean()

        future_dates = pd.date_range(start=df["Date"].max() + pd.Timedelta(days=1), periods=30)
        forecast_df = pd.DataFrame({"Date": future_dates, "Sales": avg_sales})

        st.subheader("📈 30-Day Sales Forecast")
        fig_forecast = px.line(forecast_df, x="Date", y="Sales", title="Forecasted Sales (Next 30 Days)")
        st.plotly_chart(fig_forecast, use_container_width=True)

    # -------------------------------
    # Main Data & Charts
    # -------------------------------
    st.subheader("📋 Filtered Data")
    st.dataframe(df.head(50))

    if "Sales" in df.columns:
        st.subheader("📊 Sales by Date")
        fig = px.line(df, x="Date", y="Sales", color="Region" if "Region" in df.columns else None,
                      title="Sales Over Time")
        st.plotly_chart(fig, use_container_width=True)

else:
    st.info("👆 Upload a CSV file to get started.")
