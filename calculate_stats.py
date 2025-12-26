import pandas as pd
import numpy as np
from scipy import stats
from scipy.stats import binom

# Part 1: Binomial
n, p = 10, 0.8
prob_all = binom.pmf(10, n, p)
prob_max7 = binom.cdf(7, n, p)

print("BINOMIAL RESULTS:")
print(f"P(X=10) = {prob_all:.6f} = {prob_all*100:.4f}%")
print(f"P(X≤7) = {prob_max7:.6f} = {prob_max7*100:.4f}%")

# Part 2: Dataset
df = pd.read_csv('debugging.csv')
times = df['Time Taken to fix the bug'].values

print("\nDATASET STATISTICS:")
print(f"n = {len(times)}")
print(f"Mean = {np.mean(times):.4f}")
print(f"Median = {np.median(times):.4f}")
print(f"Std = {np.std(times, ddof=1):.4f}")
print(f"Min = {np.min(times):.4f}")
print(f"Max = {np.max(times):.4f}")
print(f"Q1 = {np.percentile(times, 25):.4f}")
print(f"Q3 = {np.percentile(times, 75):.4f}")

shapiro_stat, shapiro_p = stats.shapiro(times)
print(f"\nShapiro-Wilk: stat={shapiro_stat:.6f}, p={shapiro_p:.6f}")

sample_mean = np.mean(times)
sample_std = np.std(times, ddof=1)
n = len(times)

print("\nCONFIDENCE INTERVALS:")
for cl in [0.90, 0.95, 0.99]:
    alpha = 1 - cl
    t_crit = stats.t.ppf(1 - alpha/2, df=n-1)
    margin = t_crit * (sample_std / np.sqrt(n))
    print(f"{cl*100:.0f}% CI: [{sample_mean - margin:.4f}, {sample_mean + margin:.4f}]")

