import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime, timedelta
import os

os.makedirs("output", exist_ok=True)

def generate_sample_data(n=5000):
    np.random.seed(42)
    categories = ["Electronics", "Home", "Fashion", "Books", "Sports"]
    data = {
        "order_id": range(1, n+1),
        "order_date": [datetime(2024, 1, 1) + timedelta(days=np.random.randint(0, 365)) for _ in range(n)],
        "category": np.random.choice(categories, n, p=[0.3, 0.25, 0.2, 0.15, 0.1]),
        "customer_id": np.random.randint(1, 800, n),
        "quantity": np.random.randint(1, 5, n),
        "unit_price": np.random.uniform(20, 500, n).round(2)
    }
    df = pd.DataFrame(data)
    df["revenue"] = df["quantity"] * df["unit_price"]
    df["order_date"] = pd.to_datetime(df["order_date"])
    return df

def analyze(df):
    print("=== E-Commerce Sales Analysis ===\n")
    
    total_revenue = df["revenue"].sum()
    aov = df.groupby("order_id")["revenue"].sum().mean()
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Average Order Value: ${aov:.2f}")
    
    cat_revenue = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    print("\nRevenue by Category:")
    print(cat_revenue)
    
    # Repeat customers
    orders_per_customer = df.groupby("customer_id")["order_id"].nunique()
    repeat_rate = (orders_per_customer > 1).mean() * 100
    print(f"\nRepeat Customer Rate: {repeat_rate:.1f}%")
    
    # Visualizations
    fig1 = px.bar(cat_revenue.reset_index(), x="category", y="revenue", title="Revenue by Category")
    fig1.write_html("output/revenue_by_category.html")
    
    monthly = df.set_index("order_date").resample("M")["revenue"].sum().reset_index()
    fig2 = px.line(monthly, x="order_date", y="revenue", title="Monthly Revenue Trend")
    fig2.write_html("output/monthly_trend.html")
    
    df.to_csv("output/cleaned_orders.csv", index=False)
    print("\nOutputs saved in /output folder")
    print("\nBusiness Recommendation: Prioritize Electronics & Home for growth campaigns and loyalty programs for repeat buyers.")

if __name__ == "__main__":
    df = generate_sample_data()
    analyze(df)
