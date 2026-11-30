# Reflection
# 1.
# 2.
# 3.

import matplotlib.pyplot as plt
import pandas as pd

print(f"-----Exercise 1-----")
df = pd.read_csv("data/clean_sales.csv")

region_rev = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

plt.bar(region_rev["region"], region_rev["revenue"])
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()
print(region_rev)

# The top region is South with $605,454.95 in revenue.

print(f"-----Exercise 2-----")
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
df["month"] = df["order_date"].dt.month

monthly_rev = df.groupby("month")["revenue"].sum()
print(monthly_rev)

plt.plot(monthly_rev.index, monthly_rev.values, marker="o")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

# The peak revenue month is month 12 (December) at $199,684.11, 
# which is 27.2% above the monthly average of $156,966.76.

print(f"-----Exercise 3-----")
