import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

# Project folder and dataset
BASE = Path("/home/disha/coffee_sales.csv/data")
FILE = BASE / "coffee_sales_processed.csv"

# Load the data
df = pd.read_csv(FILE)
df["transaction_date"] = pd.to_datetime(df["transaction_date"])
df["revenue"] = pd.to_numeric(df["revenue"])

# Calculate key metrics
total_revenue = df["revenue"].sum()
total_transactions = df["transaction_id"].nunique()
average_transaction = (
    df.groupby("transaction_id")["revenue"].sum().mean()
)
top_product = df.groupby("product_type")["revenue"].sum().idxmax()

print("\n===== COFFEE SHOP SALES REPORT =====")
print(f"Total revenue: ${total_revenue:,.2f}")
print(f"Total transactions: {total_transactions:,}")
print(f"Average transaction value: ${average_transaction:.2f}")
print(f"Top product by revenue: {top_product}")

# 1. Daily sales trend
daily = df.groupby("transaction_date")["revenue"].sum()
plt.figure(figsize=(12, 5))
daily.plot()
plt.title("Daily Coffee Shop Sales Trend")
plt.xlabel("Date")
plt.ylabel("Revenue ($)")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(BASE / "daily_sales_trend.png")
plt.close()

# 2. Monthly revenue
monthly = df.groupby(df["transaction_date"].dt.to_period("M"))["revenue"].sum()
plt.figure(figsize=(10, 5))
monthly.index = monthly.index.astype(str)
monthly.plot(kind="bar")
plt.title("Monthly Coffee Shop Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(BASE / "monthly_revenue.png")
plt.close()

# 3. Top five products
products = df.groupby("product_type")["revenue"].sum().nlargest(5).sort_values()
plt.figure(figsize=(10, 5))
products.plot(kind="barh")
plt.title("Top 5 Products by Revenue")
plt.xlabel("Revenue ($)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(BASE / "top5_products_revenue.png")
plt.close()

# 4. Revenue by category
categories = df.groupby("product_category")["revenue"].sum().sort_values()
plt.figure(figsize=(10, 6))
categories.plot(kind="barh")
plt.title("Revenue by Product Category")
plt.xlabel("Revenue ($)")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig(BASE / "category_revenue.png")
plt.close()

print("\nAll four charts have been generated.")

# Update the dashboard summary metrics
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Coffee Shop Sales Dashboard</title>
<style>
body{{font-family:Arial,sans-serif;background:#f5f1eb;color:#35251e;padding:24px}}
header{{background:#493125;color:white;padding:24px;border-radius:12px}}
.metrics,.charts{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;margin:20px 0}}
.card{{background:white;padding:18px;border-radius:12px;overflow:hidden}}
img{{width:100%;height:auto}}
h3{{color:#75665c}}
</style>
</head>
<body>
<header><h1>Coffee Shop Sales Dashboard</h1>
<p>Sales performance | January–June 2023</p></header>
<section class="metrics">
<div class="card"><h3>Total Revenue</h3><h2>${total_revenue:,.2f}</h2></div>
<div class="card"><h3>Total Transactions</h3><h2>{total_transactions:,}</h2></div>
<div class="card"><h3>Average Transaction Value</h3><h2>${average_transaction:.2f}</h2></div>
<div class="card"><h3>Top Product by Revenue</h3><h2>{top_product}</h2></div>
</section>
<section class="charts">
<div class="card"><h2>Daily Sales Trend</h2><img src="daily_sales_trend.png"></div>
<div class="card"><h2>Monthly Revenue</h2><img src="monthly_revenue.png"></div>
<div class="card"><h2>Top 5 Products</h2><img src="top5_products_revenue.png"></div>
<div class="card"><h2>Revenue by Category</h2><img src="category_revenue.png"></div>
</section>
</body></html>"""

(BASE / "coffee_sales_dashboard.html").write_text(html, encoding="utf-8")
print("Dashboard updated successfully.")
