# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(1)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
df = pd.DataFrame(np.random.randint(30, 100, size=(24, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i:02d}" for i in range(1, 25)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def grade(p):
    return "A" if p >= 80 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"


df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
print(df.head(), "\n\nSubject averages:\n", averages.round(2))

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, averages, color=["#3498db", "#e74c3c", "#2ecc71", "#f39c12", "#9b59b6"],
              label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average Marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight")

# (b) Pie chart
counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
explode = [0.12 if g == counts.idxmax() else 0 for g in counts.index]
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode, shadow=True, startangle=90,
       colors=["#2ecc71", "#3498db", "#f1c40f", "#e67e22", "#e74c3c"][:len(counts)])
ax.set_title("Grade Distribution")
ax.legend(counts.index, title="Grade", loc="upper right")
fig.savefig("pie_chart.png", dpi=300, bbox_inches="tight")

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#1abc9c", edgecolor="black", label="Students")
ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of Students")
ax.grid(True, linestyle=":", alpha=0.6)
ax.legend()
fig.savefig("histogram.png", dpi=300, bbox_inches="tight")

plt.show()
print("Saved: bar_chart.png, pie_chart.png, histogram.png")
