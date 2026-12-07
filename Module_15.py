import os
import calendar
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("data/clean_sales.csv")

# -- Exercise 1 --
region_rev = df.groupby("region")["revenue"].sum().reset_index()
region_rev = region_rev.sort_values(by="revenue", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(region_rev["region"], region_rev["revenue"], color="blue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top_region = region_rev.iloc[0]
print(
    f"Q1 -> Top Region: {top_region['region']} "
    f"| Revenue: ${top_region['revenue']:,.2f}"
)

# -- Exercise 2 --
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_rev = df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(10, 5))
plt.plot(
    monthly_rev.index,
    monthly_rev.values,
    marker="o",
    linestyle="-",
    color="gold",
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_month = monthly_rev.idxmax()
peak_val = monthly_rev.max()
pct_above = (peak_val - monthly_rev.mean()) / monthly_rev.mean() * 100
peak_month_name = calendar.month_name[int(peak_month)]
print(
    f"Q2 -> Peak Month: {peak_month_name} "
    f"| Revenue: ${peak_val:,.2f} "
    f"| Above Average: {pct_above:.2f}%"
)

# -- Exercise 3 --
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="red", edgecolor="black")
plt.title("Distribution of Order Sizes")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()
print(f"Q3 -> Mean Order Size: ${mean_order:,.2f}")
print(f"Q3 -> Median Order Size: ${median_order:,.2f}")

# -- Exercise 4 --

cat_rev = df.groupby("product_category")["revenue"].sum().sort_values(ascending=True)

plt.figure(figsize=(9, 5))
plt.barh(cat_rev.index, cat_rev.values, color="white")
plt.title("Total Revenue by Product Category")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

# -- Exercise 5 --
plt.figure(figsize=(8,5))
sns.barplot(data=region_rev, x="region", y="revenue", palette="Blues_d", hue="region", legend=False)
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# -- Exercise 6 --

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()

region_summary["avg_order_value"] = region_summary["total_revenue"] / region_summary["order_count"]
print(region_summary)

