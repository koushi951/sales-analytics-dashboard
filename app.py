import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title("Sales Analytics Dashboard")

conn = sqlite3.connect("data/superstore.db")
df = pd.read_sql("SELECT * FROM orders", conn)

# Sidebar filters
st.sidebar.header("Filters")
regions = st.sidebar.multiselect("Region", df["Region"].unique(), default=list(df["Region"].unique()))
categories = st.sidebar.multiselect("Category", df["Category"].unique(), default=list(df["Category"].unique()))
df = df[df["Region"].isin(regions) & df["Category"].isin(categories)]

# KPIs
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Sales", f"{df['Sales'].sum():,.0f}")
c2.metric("Total Profit", f"{df['Profit'].sum():,.0f}")
c3.metric("Total Orders", f"{df['Order ID'].nunique():,}")
c4.metric("Profit Margin", f"{df['Profit'].sum() / df['Sales'].sum():.1%}")

# Charts
left, right = st.columns(2)
with left:
    st.subheader("Profit by Category")
    st.bar_chart(df.groupby("Category")["Profit"].sum())
with right:
    st.subheader("Profit by Discount Band")
    bands = pd.cut(df["Discount"], bins=[-0.01, 0, 0.2, 0.4, 1],
                   labels=["0%", "1-20%", "21-40%", "Above 40%"])
    st.bar_chart(df.groupby(bands, observed=True)["Profit"].sum())

st.subheader("Monthly Sales Trend")
monthly = df.copy()
monthly["Order Date"] = pd.to_datetime(monthly["Order Date"])
st.line_chart(monthly.groupby(monthly["Order Date"].dt.to_period("M").astype(str))["Sales"].sum())

st.info("Insight: orders with discounts above 20% lose money overall. Capping discounts at 20% would protect profit.")