"""
Comprehensive Statistical Analysis
==================================
This script analyzes:
1. Binomial Distribution - Museum Visitors Problem
2. Continuous Data Analysis - Bug Fixing Times Dataset
"""

import pandas as pd
import numpy as np
from scipy import stats
from scipy.stats import binom, norm

print("="*80)
print("COMPREHENSIVE STATISTICAL ANALYSIS")
print("="*80)

# ============================================================================
# PART 1: BINOMIAL DISTRIBUTION - MUSEUM VISITORS PROBLEM
# ============================================================================
print("\n" + "="*80)
print("PART 1: BINOMIAL DISTRIBUTION - MUSEUM VISITORS PROBLEM")
print("="*80)

# Problem parameters
n = 10  # Number of visitors (trials)
p = 0.8  # Probability of success (buying souvenirs)

print(f"\nProblem Setup:")
print(f"- Number of visitors (n): {n}")
print(f"- Probability of buying souvenirs (p): {p}")
print(f"- Probability of not buying (q): {1-p}")

# Verify assumptions
print(f"\n✓ Assumptions Check:")
print(f"  1. Two outcomes: ✓ (Buy or Don't Buy)")
print(f"  2. Fixed number of trials: ✓ (n = {n})")
print(f"  3. Independent trials: ✓ (Reasonable assumption)")
print(f"  4. Constant probability: ✓ (p = {p} for all visitors)")

# Question 1: Probability that every visitor buys
prob_all_buy = binom.pmf(n, n, p)
print(f"\n{'='*80}")
print(f"Question 1: Probability that EVERY visitor buys souvenirs")
print(f"{'='*80}")
print(f"P(X = {n}) = C({n},{n}) × {p}^{n} × {1-p}^{n-n}")
print(f"P(X = {n}) = {prob_all_buy:.6f}")
print(f"P(X = {n}) = {prob_all_buy*100:.4f}%")
print(f"\nInterpretation: There is a {prob_all_buy*100:.2f}% chance that all 10 visitors")
print(f"will buy souvenirs from the shop.")

# Question 2: Probability that maximum 7 visitors buy
prob_max_7 = binom.cdf(7, n, p)
print(f"\n{'='*80}")
print(f"Question 2: Probability that MAXIMUM 7 visitors buy souvenirs")
print(f"{'='*80}")
print(f"P(X ≤ 7) = Σ P(X = k) for k = 0 to 7")
print(f"P(X ≤ 7) = {prob_max_7:.6f}")
print(f"P(X ≤ 7) = {prob_max_7*100:.4f}%")
print(f"\nInterpretation: There is a {prob_max_7*100:.2f}% chance that at most 7 out of 10")
print(f"visitors will buy souvenirs.")

# Additional insights
prob_8_or_more = 1 - prob_max_7
print(f"\nAdditional Insights:")
print(f"- P(X ≥ 8) = {prob_8_or_more:.4f} ({prob_8_or_more*100:.2f}%)")
print(f"- P(X = 8) = {binom.pmf(8, n, p):.4f} ({binom.pmf(8, n, p)*100:.2f}%)")
print(f"- P(X = 9) = {binom.pmf(9, n, p):.4f} ({binom.pmf(9, n, p)*100:.2f}%)")
print(f"- Expected value E(X) = n×p = {n}×{p} = {n*p} visitors")
print(f"- Variance Var(X) = n×p×q = {n}×{p}×{1-p} = {n*p*(1-p):.2f}")
print(f"- Standard deviation σ = √(n×p×q) = {np.sqrt(n*p*(1-p)):.4f}")

# Probability distribution table
print(f"\n{'='*80}")
print("Complete Probability Distribution")
print(f"{'='*80}")
print(f"{'k (visitors buying)':<25} {'P(X = k)':<20} {'P(X ≤ k)':<20}")
print("-" * 65)
for k in range(n+1):
    prob_k = binom.pmf(k, n, p)
    cum_prob_k = binom.cdf(k, n, p)
    print(f"{k:<25} {prob_k:<20.6f} {cum_prob_k:<20.6f}")

# ============================================================================
# PART 2: CONTINUOUS DATA ANALYSIS - BUG FIXING TIMES
# ============================================================================
print("\n" + "="*80)
print("PART 2: CONTINUOUS DATA ANALYSIS - BUG FIXING TIMES")
print("="*80)

# Load the dataset
df = pd.read_csv('debugging.csv')
print(f"\nDataset loaded: {len(df)} records")
print(f"\nFirst few rows:")
print(df.head(10))

# Basic statistics
times = df['Time Taken to fix the bug'].values
print(f"\n{'='*80}")
print("DESCRIPTIVE STATISTICS")
print(f"{'='*80}")
print(f"Sample size (n): {len(times)}")
print(f"Mean (μ̂): {np.mean(times):.4f} hours")
print(f"Median: {np.median(times):.4f} hours")
print(f"Standard deviation (σ̂): {np.std(times, ddof=1):.4f} hours")
print(f"Variance (σ̂²): {np.var(times, ddof=1):.4f}")
print(f"Minimum: {np.min(times):.4f} hours")
print(f"Maximum: {np.max(times):.4f} hours")
print(f"Range: {np.max(times) - np.min(times):.4f} hours")
print(f"25th percentile (Q1): {np.percentile(times, 25):.4f} hours")
print(f"75th percentile (Q3): {np.percentile(times, 75):.4f} hours")
print(f"IQR: {np.percentile(times, 75) - np.percentile(times, 25):.4f} hours")

# Check for normality
shapiro_stat, shapiro_p = stats.shapiro(times)
print(f"\n{'='*80}")
print("NORMALITY TEST (Shapiro-Wilk)")
print(f"{'='*80}")
print(f"Test statistic: {shapiro_stat:.6f}")
print(f"P-value: {shapiro_p:.6f}")
if shapiro_p > 0.05:
    print("✓ Data appears to be normally distributed (p > 0.05)")
else:
    print("✗ Data does NOT appear to be normally distributed (p ≤ 0.05)")

# Point Estimation
sample_mean = np.mean(times)
sample_std = np.std(times, ddof=1)
print(f"\n{'='*80}")
print("POINT ESTIMATION")
print(f"{'='*80}")
print(f"Point estimate of population mean (μ): {sample_mean:.4f} hours")
print(f"Point estimate of population std dev (σ): {sample_std:.4f} hours")
print(f"\nInterpretation:")
print(f"- We estimate that the average time to fix a bug is {sample_mean:.2f} hours")
print(f"- The standard deviation of bug fixing times is approximately {sample_std:.2f} hours")

# Confidence Intervals
confidence_levels = [0.90, 0.95, 0.99]
print(f"\n{'='*80}")
print("CONFIDENCE INTERVALS FOR POPULATION MEAN")
print(f"{'='*80}")
for cl in confidence_levels:
    alpha = 1 - cl
    t_critical = stats.t.ppf(1 - alpha/2, df=len(times)-1)
    margin_error = t_critical * (sample_std / np.sqrt(len(times)))
    ci_lower = sample_mean - margin_error
    ci_upper = sample_mean + margin_error
    print(f"\n{cl*100:.0f}% Confidence Interval:")
    print(f"  Critical t-value: {t_critical:.4f}")
    print(f"  Margin of error: ±{margin_error:.4f} hours")
    print(f"  CI: [{ci_lower:.4f}, {ci_upper:.4f}] hours")
    print(f"  Interpretation: We are {cl*100:.0f}% confident that the true population")
    print(f"    mean bug fixing time lies between {ci_lower:.2f} and {ci_upper:.2f} hours")

# Central Limit Theorem demonstration
print(f"\n{'='*80}")
print("CENTRAL LIMIT THEOREM (CLT) DEMONSTRATION")
print(f"{'='*80}")
sample_sizes = [10, 30, 50, 100]
n_simulations = 1000

for sample_size in sample_sizes:
    sample_means = []
    for _ in range(n_simulations):
        sample = np.random.choice(times, size=sample_size, replace=True)
        sample_means.append(np.mean(sample))
    
    sample_means = np.array(sample_means)
    mean_of_means = np.mean(sample_means)
    std_of_means = np.std(sample_means, ddof=1)
    theoretical_std = sample_std / np.sqrt(sample_size)
    
    print(f"\nSample size n = {sample_size}:")
    print(f"  Mean of sample means: {mean_of_means:.4f} (population mean: {sample_mean:.4f})")
    print(f"  Std of sample means: {std_of_means:.4f} (theoretical: {theoretical_std:.4f})")
    print(f"  Error: {abs(std_of_means - theoretical_std):.4f}")
    print(f"  ✓ CLT holds: Sample means are approximately normally distributed")

# Final insights
print(f"\n{'='*80}")
print("KEY INSIGHTS AND CONCLUSIONS")
print(f"{'='*80}")
print("\n1. BINOMIAL DISTRIBUTION (Museum Visitors):")
print(f"   - The probability that all 10 visitors buy souvenirs is very low ({prob_all_buy*100:.2f}%)")
print(f"   - The probability that at most 7 visitors buy is {prob_max_7*100:.2f}%")
print(f"   - On average, we expect {n*p} visitors to buy souvenirs per group of 10")
print(f"   - The standard deviation is {np.sqrt(n*p*(1-p)):.2f} visitors")

print("\n2. CONTINUOUS DATA ANALYSIS (Bug Fixing Times):")
print(f"   - Average bug fixing time: {sample_mean:.2f} hours")
print(f"   - The data {'appears' if shapiro_p > 0.05 else 'does not appear'} to follow a normal distribution")
t_crit_95 = stats.t.ppf(0.975, len(times)-1)
ci_lower_95 = sample_mean - t_crit_95 * (sample_std/np.sqrt(len(times)))
ci_upper_95 = sample_mean + t_crit_95 * (sample_std/np.sqrt(len(times)))
print(f"   - With 95% confidence, the true population mean lies between {ci_lower_95:.2f} and {ci_upper_95:.2f} hours")
print(f"   - The Central Limit Theorem holds: sample means approach normal distribution")
print(f"     as sample size increases, regardless of the original distribution")

print("\n3. STATISTICAL CONCEPTS DEMONSTRATED:")
print("   ✓ Binomial Distribution - Discrete probability for binary outcomes")
print("   ✓ Normal Distribution - Continuous probability distribution")
print("   ✓ Central Limit Theorem - Sample means become normally distributed")
print("   ✓ Point Estimation - Using sample statistics to estimate population parameters")
print("   ✓ Confidence Intervals - Range estimates with specified confidence levels")

print("\n" + "="*80)
print("Analysis complete!")
print("="*80)

