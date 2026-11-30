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
