# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 5 | Question: 5.3
# Executive Business Analytics Dashboard (2 x 2 subplots)
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter

np.random.seed(3)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = np.array([220, 240, 260, 255, 290, 310, 330, 320, 350, 370, 400, 450]) * 1000
expenses = np.array([180, 190, 200, 205, 220, 230, 240, 250, 255, 270, 290, 310]) * 1000
profit = revenue - expenses
ad_spend = np.array([15, 18, 20, 19, 25, 28, 30, 27, 32, 35, 40, 48]) * 1000
categories = ["Electronics", "Clothing", "Home", "Sports", "Books"]
cat_sales = [520, 340, 410, 260, 150]
orders = np.random.normal(1500, 400, 500)

fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle("Executive Business Analytics Dashboard - 2026", fontsize=18, fontweight="bold")
fmt_k = FuncFormatter(lambda x, _: f"{x/1000:.0f}K")

# (1) Line plot
ax = axes[0, 0]
ax.plot(months, revenue, marker="o", color="#2980b9", linewidth=2, label="Revenue")
ax.plot(months, expenses, marker="s", color="#c0392b", linewidth=2, linestyle="--", label="Expenses")
ax.set(title="Monthly Revenue vs Expenses", xlabel="Month", ylabel="Amount (Rs.)")
ax.yaxis.set_major_formatter(fmt_k)
ax.legend()
ax.grid(alpha=0.4)

# (2) Scatter plot
ax = axes[0, 1]
sc = ax.scatter(ad_spend, profit, c=range(12), cmap="viridis", s=90, edgecolor="black", label="Month")
m, c = np.polyfit(ad_spend, profit, 1)
ax.plot(ad_spend, m * ad_spend + c, color="red", linestyle=":", label="Trend")
ax.set(title="Ad Spend vs Profit", xlabel="Ad Spend (Rs.)", ylabel="Profit (Rs.)")
ax.xaxis.set_major_formatter(fmt_k)
ax.yaxis.set_major_formatter(fmt_k)
ax.legend()
ax.grid(alpha=0.4)

# (3) Bar chart
ax = axes[1, 0]
bars = ax.bar(categories, cat_sales, color=["#e67e22", "#16a085", "#8e44ad", "#2c3e50", "#d35400"], label="Sales (K)")
ax.bar_label(bars, padding=2)
ax.set(title="Category-wise Sales", xlabel="Category", ylabel="Sales (in thousands)")
ax.legend()
ax.grid(axis="y", alpha=0.4)

# (4) Histogram
ax = axes[1, 1]
ax.hist(orders, bins=20, color="#27ae60", edgecolor="white", label="Orders")
ax.axvline(orders.mean(), color="black", linestyle="--", label=f"Mean = {orders.mean():.0f}")
ax.set(title="Order Value Distribution", xlabel="Order Value (Rs.)", ylabel="Frequency")
ax.legend()
ax.grid(alpha=0.4)

plt.tight_layout(rect=[0, 0, 1, 0.95])
fig.savefig("dashboard.png", dpi=300)
plt.show()
print("Saved dashboard.png")
