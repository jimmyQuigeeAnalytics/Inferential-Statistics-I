"""
Comprehensive Statistical Analysis
==================================
This script analyzes:
1. Binomial Distribution - Museum Visitors Problem
2. Continuous Data Analysis - Bug Fixing Times Dataset
   - Normal Distribution
   - Central Limit Theorem
   - Point Estimation
   - Confidence Intervals
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from scipy.stats import binom, norm, uniform
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)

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

# Visualize binomial distribution
fig, axes = plt.subplots(2, 2, figsize=(15, 12))
fig.suptitle('Binomial Distribution Analysis - Museum Visitors Problem', 
             fontsize=16, fontweight='bold')

# PMF
x = np.arange(0, n+1)
pmf_values = binom.pmf(x, n, p)
axes[0, 0].bar(x, pmf_values, color='steelblue', alpha=0.7, edgecolor='black')
axes[0, 0].axvline(n, color='red', linestyle='--', linewidth=2, label=f'All buy (X={n})')
axes[0, 0].axvline(7, color='green', linestyle='--', linewidth=2, label='Max 7 (X≤7)')
axes[0, 0].set_xlabel('Number of Visitors Buying Souvenirs', fontsize=11)
axes[0, 0].set_ylabel('Probability', fontsize=11)
axes[0, 0].set_title('Probability Mass Function (PMF)', fontsize=12, fontweight='bold')
axes[0, 0].legend()
axes[0, 0].grid(True, alpha=0.3)

# CDF
cdf_values = binom.cdf(x, n, p)
axes[0, 1].plot(x, cdf_values, marker='o', linewidth=2, markersize=8, color='darkgreen')
axes[0, 1].axhline(prob_max_7, color='red', linestyle='--', linewidth=2, 
                   label=f'P(X≤7) = {prob_max_7:.4f}')
axes[0, 1].axvline(7, color='red', linestyle='--', linewidth=1, alpha=0.5)
axes[0, 1].set_xlabel('Number of Visitors Buying Souvenirs', fontsize=11)
axes[0, 1].set_ylabel('Cumulative Probability', fontsize=11)
axes[0, 1].set_title('Cumulative Distribution Function (CDF)', fontsize=12, fontweight='bold')
axes[0, 1].legend()
axes[0, 1].grid(True, alpha=0.3)

# Highlight Question 1
axes[1, 0].bar(x, pmf_values, color='lightgray', alpha=0.5, edgecolor='black')
axes[1, 0].bar(n, pmf_values[n], color='red', alpha=0.8, edgecolor='black', 
               label=f'P(X={n}) = {prob_all_buy:.4f}')
axes[1, 0].set_xlabel('Number of Visitors Buying Souvenirs', fontsize=11)
axes[1, 0].set_ylabel('Probability', fontsize=11)
axes[1, 0].set_title('Question 1: Probability All Visitors Buy', fontsize=12, fontweight='bold')
axes[1, 0].legend()
axes[1, 0].grid(True, alpha=0.3)

# Highlight Question 2
colors = ['green' if i <= 7 else 'lightgray' for i in x]
axes[1, 1].bar(x, pmf_values, color=colors, alpha=0.7, edgecolor='black')
axes[1, 1].axvline(7, color='green', linestyle='--', linewidth=2, 
                   label=f'P(X≤7) = {prob_max_7:.4f}')
axes[1, 1].set_xlabel('Number of Visitors Buying Souvenirs', fontsize=11)
axes[1, 1].set_ylabel('Probability', fontsize=11)
axes[1, 1].set_title('Question 2: Probability Maximum 7 Buy', fontsize=12, fontweight='bold')
axes[1, 1].legend()
axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('binomial_analysis.png', dpi=300, bbox_inches='tight')
print(f"\n✓ Binomial distribution visualization saved as 'binomial_analysis.png'")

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

fig_clt, axes_clt = plt.subplots(2, 2, figsize=(15, 12))
fig_clt.suptitle('Central Limit Theorem Demonstration', fontsize=16, fontweight='bold')
axes_clt = axes_clt.flatten()

for idx, sample_size in enumerate(sample_sizes):
    sample_means = []
    for _ in range(n_simulations):
        sample = np.random.choice(times, size=sample_size, replace=True)
        sample_means.append(np.mean(sample))
    
    sample_means = np.array(sample_means)
    mean_of_means = np.mean(sample_means)
    std_of_means = np.std(sample_means, ddof=1)
    theoretical_std = sample_std / np.sqrt(sample_size)
    
    axes_clt[idx].hist(sample_means, bins=30, density=True, alpha=0.7, 
                       color='steelblue', edgecolor='black')
    
    # Overlay normal distribution
    x_norm = np.linspace(sample_means.min(), sample_means.max(), 100)
    y_norm = norm.pdf(x_norm, loc=sample_mean, scale=theoretical_std)
    axes_clt[idx].plot(x_norm, y_norm, 'r-', linewidth=2, 
                       label=f'N(μ={sample_mean:.2f}, σ/√n={theoretical_std:.3f})')
    
    axes_clt[idx].axvline(mean_of_means, color='green', linestyle='--', 
                           linewidth=2, label=f'Sample mean: {mean_of_means:.3f}')
    axes_clt[idx].set_xlabel('Sample Mean (hours)', fontsize=10)
    axes_clt[idx].set_ylabel('Density', fontsize=10)
    axes_clt[idx].set_title(f'n = {sample_size}\nMean of means: {mean_of_means:.3f}, '
                           f'Std: {std_of_means:.3f} (theoretical: {theoretical_std:.3f})',
                           fontsize=11, fontweight='bold')
    axes_clt[idx].legend(fontsize=9)
    axes_clt[idx].grid(True, alpha=0.3)
    
    print(f"\nSample size n = {sample_size}:")
    print(f"  Mean of sample means: {mean_of_means:.4f} (population mean: {sample_mean:.4f})")
    print(f"  Std of sample means: {std_of_means:.4f} (theoretical: {theoretical_std:.4f})")
    print(f"  Error: {abs(std_of_means - theoretical_std):.4f}")

plt.tight_layout()
plt.savefig('clt_demonstration.png', dpi=300, bbox_inches='tight')
print(f"\n✓ CLT demonstration saved as 'clt_demonstration.png'")

# Comprehensive visualization
fig_comp, axes_comp = plt.subplots(2, 3, figsize=(18, 12))
fig_comp.suptitle('Comprehensive Analysis of Bug Fixing Times', fontsize=16, fontweight='bold')

# Histogram with normal overlay
axes_comp[0, 0].hist(times, bins=30, density=True, alpha=0.7, color='steelblue', 
                     edgecolor='black', label='Data')
x_norm = np.linspace(times.min(), times.max(), 100)
y_norm = norm.pdf(x_norm, loc=sample_mean, scale=sample_std)
axes_comp[0, 0].plot(x_norm, y_norm, 'r-', linewidth=2, 
                     label=f'Normal(μ={sample_mean:.2f}, σ={sample_std:.2f})')
axes_comp[0, 0].set_xlabel('Time (hours)', fontsize=11)
axes_comp[0, 0].set_ylabel('Density', fontsize=11)
axes_comp[0, 0].set_title('Distribution with Normal Overlay', fontsize=12, fontweight='bold')
axes_comp[0, 0].legend()
axes_comp[0, 0].grid(True, alpha=0.3)

# Q-Q Plot
stats.probplot(times, dist="norm", plot=axes_comp[0, 1])
axes_comp[0, 1].set_title('Q-Q Plot (Normal Distribution)', fontsize=12, fontweight='bold')
axes_comp[0, 1].grid(True, alpha=0.3)

# Box plot
axes_comp[0, 2].boxplot(times, vert=True, patch_artist=True,
                        boxprops=dict(facecolor='steelblue', alpha=0.7))
axes_comp[0, 2].set_ylabel('Time (hours)', fontsize=11)
axes_comp[0, 2].set_title('Box Plot', fontsize=12, fontweight='bold')
axes_comp[0, 2].grid(True, alpha=0.3)

# Confidence intervals visualization
ci_data = []
for cl in confidence_levels:
    alpha = 1 - cl
    t_critical = stats.t.ppf(1 - alpha/2, df=len(times)-1)
    margin_error = t_critical * (sample_std / np.sqrt(len(times)))
    ci_data.append({
        'level': cl*100,
        'lower': sample_mean - margin_error,
        'upper': sample_mean + margin_error,
        'width': 2 * margin_error
    })

ci_df = pd.DataFrame(ci_data)
y_pos = np.arange(len(ci_df))
axes_comp[1, 0].barh(y_pos, ci_df['width'], left=ci_df['lower'], 
                     height=0.6, alpha=0.7, color='steelblue', edgecolor='black')
axes_comp[1, 0].axvline(sample_mean, color='red', linestyle='--', linewidth=2, 
                        label=f'Sample mean: {sample_mean:.2f}')
axes_comp[1, 0].set_yticks(y_pos)
axes_comp[1, 0].set_yticklabels([f"{int(x)}%" for x in ci_df['level']])
axes_comp[1, 0].set_xlabel('Time (hours)', fontsize=11)
axes_comp[1, 0].set_title('Confidence Intervals for Population Mean', 
                          fontsize=12, fontweight='bold')
axes_comp[1, 0].legend()
axes_comp[1, 0].grid(True, alpha=0.3)

# Cumulative distribution
sorted_times = np.sort(times)
cumulative = np.arange(1, len(sorted_times) + 1) / len(sorted_times)
axes_comp[1, 1].plot(sorted_times, cumulative, linewidth=2, color='steelblue')
axes_comp[1, 1].set_xlabel('Time (hours)', fontsize=11)
axes_comp[1, 1].set_ylabel('Cumulative Probability', fontsize=11)
axes_comp[1, 1].set_title('Empirical Cumulative Distribution Function', 
                          fontsize=12, fontweight='bold')
axes_comp[1, 1].grid(True, alpha=0.3)

# Summary statistics table
summary_stats = {
    'Statistic': ['Mean', 'Median', 'Std Dev', 'Min', 'Max', 'Q1', 'Q3', 'IQR'],
    'Value': [
        f"{np.mean(times):.2f}",
        f"{np.median(times):.2f}",
        f"{np.std(times, ddof=1):.2f}",
        f"{np.min(times):.2f}",
        f"{np.max(times):.2f}",
        f"{np.percentile(times, 25):.2f}",
        f"{np.percentile(times, 75):.2f}",
        f"{np.percentile(times, 75) - np.percentile(times, 25):.2f}"
    ]
}
summary_df = pd.DataFrame(summary_stats)
axes_comp[1, 2].axis('tight')
axes_comp[1, 2].axis('off')
table = axes_comp[1, 2].table(cellText=summary_df.values, colLabels=summary_df.columns,
                              cellLoc='center', loc='center', bbox=[0, 0, 1, 1])
table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1, 2)
axes_comp[1, 2].set_title('Summary Statistics', fontsize=12, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig('comprehensive_analysis.png', dpi=300, bbox_inches='tight')
print(f"\n✓ Comprehensive analysis visualization saved as 'comprehensive_analysis.png'")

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
print(f"   - With 95% confidence, the true population mean lies between "
      f"{sample_mean - stats.t.ppf(0.975, len(times)-1) * (sample_std/np.sqrt(len(times))):.2f} and "
      f"{sample_mean + stats.t.ppf(0.975, len(times)-1) * (sample_std/np.sqrt(len(times))):.2f} hours")
print(f"   - The Central Limit Theorem holds: sample means approach normal distribution")
print(f"     as sample size increases, regardless of the original distribution")

print("\n3. STATISTICAL CONCEPTS DEMONSTRATED:")
print("   ✓ Binomial Distribution - Discrete probability for binary outcomes")
print("   ✓ Normal Distribution - Continuous probability distribution")
print("   ✓ Central Limit Theorem - Sample means become normally distributed")
print("   ✓ Point Estimation - Using sample statistics to estimate population parameters")
print("   ✓ Confidence Intervals - Range estimates with specified confidence levels")

print("\n" + "="*80)
print("Analysis complete! All visualizations have been saved.")
print("="*80)

