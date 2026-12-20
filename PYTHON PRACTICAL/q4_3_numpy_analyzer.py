# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 4 | Question: 4.3
# NumPy Numerical Weather/Sales Matrix Analyzer
import numpy as np

np.random.seed(7)
flat = np.random.randint(100, 1000, size=120).astype(float)   # 1D array of 120 values
data = flat.reshape(30, 4)                                    # 30 days x 4 stores
weekly = flat.reshape(3, 10, 4)                               # weekly view (3, 10, 4)
print("Shapes:", flat.shape, data.shape, weekly.shape)

# Statistics
print("\nRow-wise (per day) sum, first 5 :", data.sum(axis=1)[:5])
print("Column-wise sum (per store)     :", data.sum(axis=0))
print("Column-wise mean                :", data.mean(axis=0).round(2))
print("Column-wise std                 :", data.std(axis=0).round(2))
print("Best day per store (argmax)     :", data.argmax(axis=0))
print("Best store per day, first 5     :", data.argmax(axis=1)[:5])

# Slicing
print("\nFirst 7 days, store 0 :", data[:7, 0])
print("Block 2 (days 11-20), store 3 mean:", weekly[1, :, 3].mean().round(2))
print("Last 3 days, all stores:\n", data[-3:])

# Boolean indexing: outliers above 90th percentile
p90 = np.percentile(data, 90)
outliers = data[data > p90]
print(f"\n90th percentile = {p90:.2f} | {outliers.size} outliers:", np.sort(outliers))

# Broadcasting
share = data / data.sum(axis=1, keepdims=True) * 100          # % share per day
with_tax = data * 1.18                                        # 18% tax
normalized = (data - data.mean(axis=0)) / data.std(axis=0)    # z-score per store
print("\nStore share (%) on day 1:", share[0].round(2))
print("Day 1 with 18% tax      :", with_tax[0].round(2))
print("Normalized day 1        :", normalized[0].round(2))

# Replace invalid values with masked medians
dirty = data.copy()
dirty[[2, 9, 15], [0, 1, 3]] = -1                             # inject invalid values
masked = np.ma.masked_less(dirty, 0)
medians = np.ma.median(masked, axis=0)
clean = np.where(dirty < 0, medians, dirty)
print("\nColumn medians used:", medians.round(2))
print("Any invalid left?   :", bool((clean < 0).any()))
