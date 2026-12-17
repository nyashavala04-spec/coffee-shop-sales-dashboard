
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Configuration
st.set_page_config(
    page_title="Coffee Shop Sales Dashboard",
    layout="wide"
)

st.title("☕ Coffee Shop Sales Dashboard")

# Load Dataset
p = "/home/disha/coffee_sales.csv/data/coffee_sales_processed.csv"
df = pd.read_csv(p)

df["transaction_date"] = pd.to_datetime(df["transaction_date"])

# Sidebar Filters
st.sidebar.header("Dashboard Filters")

# Category Filter
categories = ["All"] + sorted(
    df["product_category"].dropna().unique().tolist()
)

selected = st.sidebar.selectbox(
    "Select Category",
    categories
)

# Store Location Filter
stores = ["All"] + sorted(
    df["store_location"].dropna().unique().tolist()
)

selected_store = st.sidebar.selectbox(
    "Select Store Location",
    stores
)

# Date Range Filter
st.sidebar.subheader("Date Filter")

min_date = df["transaction_date"].min().date()
max_date = df["transaction_date"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Apply Filters
if selected != "All":
    df = df[df["product_category"] == selected]

if selected_store != "All":
    df = df[df["store_location"] == selected_store]

if len(date_range) == 2:
    start_date, end_date = date_range

    df = df[
        (df["transaction_date"].dt.date >= start_date) &
        (df["transaction_date"].dt.date <= end_date)
    ]

# Sales Overview
st.subheader("Sales Overview")

col1, col2, col3, col4 = st.columns(4)

total_revenue = df["revenue"].sum()
total_transactions = df["transaction_id"].nunique()
total_quantity = df["transaction_qty"].sum()

average_transaction_value = (
    total_revenue / total_transactions
    if total_transactions > 0 else 0
)

col1.metric("Total Revenue", f"${total_revenue:,.2f}")
col2.metric("Total Transactions", f"{total_transactions:,}")
col3.metric("Total Quantity Sold", f"{total_quantity:,}")
col4.metric("Average Transaction Value", f"${average_transaction_value:,.2f}")

# Monthly Revenue Chart
st.subheader("Monthly Revenue Analysis")

monthly = df.groupby(
    df["transaction_date"].dt.to_period("M")
)["revenue"].sum()

monthly.index = monthly.index.astype(str)

fig, ax = plt.subplots(figsize=(12, 5))
monthly.plot(kind="bar", ax=ax)

ax.set_xlabel("Month")
ax.set_ylabel("Revenue")
ax.set_title("Monthly Revenue")

plt.xticks(rotation=45)
st.pyplot(fig)

# Sales by Product Category
st.subheader("Sales by Product Category")

category_sales = df.groupby(
    "product_category"
)["revenue"].sum().sort_values(ascending=False)

fig2, ax2 = plt.subplots(figsize=(10, 5))
category_sales.plot(kind="bar", ax=ax2)

ax2.set_xlabel("Product Category")
ax2.set_ylabel("Revenue")
ax2.set_title("Revenue by Product Category")

plt.xticks(rotation=45)
st.pyplot(fig2)

# Sales by Store Location
st.subheader("Sales by Store Location")

store_sales = df.groupby(
    "store_location"
)["revenue"].sum().sort_values(ascending=False)

fig3, ax3 = plt.subplots(figsize=(10, 5))
store_sales.plot(kind="bar", ax=ax3)

ax3.set_xlabel("Store Location")
ax3.set_ylabel("Revenue")
ax3.set_title("Revenue by Store")

plt.xticks(rotation=45)
st.pyplot(fig3)

# Daily Sales Trend
st.subheader("Daily Sales Trend")

daily_sales = df.groupby(
    df["transaction_date"].dt.date
)["revenue"].sum()

fig4, ax4 = plt.subplots(figsize=(12, 5))
daily_sales.plot(kind="line", ax=ax4)

ax4.set_xlabel("Date")
ax4.set_ylabel("Revenue")
ax4.set_title("Daily Sales Trend")
ax4.grid(True)

st.pyplot(fig4)

# Top 10 Best-Selling Products
st.subheader("Top 10 Best-Selling Products")

top_products = df.groupby(
    "product_detail"
)["transaction_qty"].sum().sort_values(
    ascending=False
).head(10)

fig5, ax5 = plt.subplots(figsize=(12, 6))

top_products.sort_values().plot(
    kind="barh",
    ax=ax5
)

ax5.set_xlabel("Quantity Sold")
ax5.set_ylabel("Product")
ax5.set_title("Top 10 Best-Selling Products")

st.pyplot(fig5)

# Sales by Hour
st.subheader("Sales by Hour")

hourly_sales = df.groupby("hour")["revenue"].sum()

fig6, ax6 = plt.subplots(figsize=(12, 5))

hourly_sales.plot(kind="bar", ax=ax6)

ax6.set_xlabel("Hour of Day")
ax6.set_ylabel("Revenue")
ax6.set_title("Hourly Revenue Analysis")

plt.xticks(rotation=0)

st.pyplot(fig6)

# Sales by Day of Week
st.subheader("Sales by Day of Week")

weekday_sales = df.groupby("day_of_week")["revenue"].sum()

fig7, ax7 = plt.subplots(figsize=(10, 5))

weekday_sales.plot(kind="bar", ax=ax7)

ax7.set_xlabel("Day of Week")
ax7.set_ylabel("Revenue")
ax7.set_title("Revenue by Day of Week")

plt.xticks(rotation=45)

st.pyplot(fig7)

# Revenue by Product Type
st.subheader("Revenue by Product Type")

product_type_sales = df.groupby(
    "product_type"
)["revenue"].sum().sort_values(
    ascending=False
).head(10)

fig8, ax8 = plt.subplots(figsize=(12, 6))

product_type_sales.sort_values().plot(
    kind="barh",
    ax=ax8
)

ax8.set_xlabel("Revenue")
ax8.set_ylabel("Product Type")
ax8.set_title("Top 10 Product Types by Revenue")

st.pyplot(fig8)

# Revenue vs Quantity Sold Analysis
st.subheader("Revenue vs Quantity Sold Analysis")

product_analysis = df.groupby(
    "product_type"
).agg({
    "revenue": "sum",
    "transaction_qty": "sum"
})

fig9, ax9 = plt.subplots(figsize=(12, 6))

ax9.scatter(
    product_analysis["transaction_qty"],
    product_analysis["revenue"]
)

ax9.set_xlabel("Total Quantity Sold")
ax9.set_ylabel("Total Revenue")
ax9.set_title("Revenue vs Quantity Sold")
ax9.grid(True)

st.pyplot(fig9)
# Download Filtered Sales Data
csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Sales Data",
    data=csv,
    file_name="coffee_shop_filtered_sales.csv",
    mime="text/csv"
)




# Data Preview
st.subheader("Data Preview")

st.dataframe(df.head(10))

# Data Information
st.subheader("Data Information")

col1, col2 = st.columns(2)

col1.metric("Total Rows", len(df))
col2.metric("Total Columns", len(df.columns))

st.write("Column Names:")
st.write(df.columns.tolist())

st.success("☕ Coffee Shop Sales Dashboard Loaded Successfully!")

