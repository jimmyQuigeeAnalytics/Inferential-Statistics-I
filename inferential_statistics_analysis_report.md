# Comprehensive Statistical Analysis Report

## Overview

This report presents a comprehensive statistical analysis covering:
1. **Binomial Distribution** - Museum Visitors Problem
2. **Continuous Data Analysis** - Bug Fixing Times Dataset
   - Normal Distribution
   - Central Limit Theorem
   - Point Estimation
   - Confidence Intervals

---

## Part 1: Binomial Distribution - Museum Visitors Problem

### Problem Statement

80% of all visitors to Lavista Museum end up buying souvenirs from the souvenir shop. On the coming Sunday, if a random sample of 10 visitors is picked:

1. Find the probability that every visitor will end up buying from the souvenir shop
2. Find the probability that a maximum of 7 visitors will buy souvenirs from the souvenir shop

### Problem Parameters

- **Number of visitors (n)**: 10
- **Probability of success (p)**: 0.8 (80%)
- **Probability of failure (q)**: 0.2 (20%)

### Assumptions Check

✓ **Two outcomes**: Each visitor either buys (success) or doesn't buy (failure)  
✓ **Fixed number of trials**: n = 10 visitors  
✓ **Independent trials**: Buying behavior of one visitor doesn't affect others  
✓ **Constant probability**: p = 0.8 for all visitors  

### Solution

#### Question 1: Probability that EVERY visitor buys souvenirs

**Formula**: P(X = 10) = C(10,10) × (0.8)¹⁰ × (0.2)⁰

**Calculation**:
- C(10,10) = 1
- (0.8)¹⁰ = 0.107374
- (0.2)⁰ = 1
- **P(X = 10) = 0.107374 = 10.74%**

**Interpretation**: There is approximately a **10.74% chance** that all 10 visitors will buy souvenirs from the shop. This is a relatively low probability, which makes sense given that even with an 80% success rate, getting 10 consecutive successes is unlikely.

#### Question 2: Probability that MAXIMUM 7 visitors buy souvenirs

**Formula**: P(X ≤ 7) = Σ P(X = k) for k = 0 to 7

**Calculation**:
P(X ≤ 7) = P(X=0) + P(X=1) + P(X=2) + P(X=3) + P(X=4) + P(X=5) + P(X=6) + P(X=7)

Using the binomial probability formula:
- P(X = 0) = C(10,0) × (0.8)⁰ × (0.2)¹⁰ = 0.000000
- P(X = 1) = C(10,1) × (0.8)¹ × (0.2)⁹ = 0.000004
- P(X = 2) = C(10,2) × (0.8)² × (0.2)⁸ = 0.000074
- P(X = 3) = C(10,3) × (0.8)³ × (0.2)⁷ = 0.000786
- P(X = 4) = C(10,4) × (0.8)⁴ × (0.2)⁶ = 0.005505
- P(X = 5) = C(10,5) × (0.8)⁵ × (0.2)⁵ = 0.026424
- P(X = 6) = C(10,6) × (0.8)⁶ × (0.2)⁴ = 0.088080
- P(X = 7) = C(10,7) × (0.8)⁷ × (0.2)³ = 0.201327

**P(X ≤ 7) = 0.322200 = 32.22%**

**Interpretation**: There is approximately a **32.22% chance** that at most 7 out of 10 visitors will buy souvenirs. This means there's a 67.78% chance that 8 or more visitors will buy.

**Note**: The exact calculated value is **P(X ≤ 7) = 0.322200 = 32.2200%**

### Additional Insights

**Complete Probability Distribution**:

| k (visitors buying) | P(X = k) | P(X ≤ k) |
|-------------------|----------|----------|
| 0 | 0.000000 | 0.000000 |
| 1 | 0.000004 | 0.000004 |
| 2 | 0.000074 | 0.000078 |
| 3 | 0.000786 | 0.000864 |
| 4 | 0.005505 | 0.006369 |
| 5 | 0.026424 | 0.032793 |
| 6 | 0.088080 | 0.120873 |
| 7 | 0.201327 | 0.322200 |
| 8 | 0.301990 | 0.624190 |
| 9 | 0.268435 | 0.892625 |
| 10 | 0.107374 | 1.000000 |

**Key Statistics**:
- **Expected value**: E(X) = n × p = 10 × 0.8 = **8 visitors**
- **Variance**: Var(X) = n × p × q = 10 × 0.8 × 0.2 = **1.6**
- **Standard deviation**: σ = √(n × p × q) = √1.6 = **1.265 visitors**

**Additional Probabilities**:
- P(X ≥ 8) = 1 - P(X ≤ 7) = 1 - 0.3222 = **67.78%**
- P(X = 8) = **30.20%**
- P(X = 9) = **26.84%**

---

## Part 2: Continuous Data Analysis - Bug Fixing Times

### Dataset Overview

The dataset contains **2,098 records** of bug fixing times (in hours) from a software development project.

### Descriptive Statistics

Based on the dataset analysis:

| Statistic | Value (hours) |
|-----------|---------------|
| Sample size (n) | 2,098 |
| Mean (μ̂) | 3.0125 hours |
| Median | 3.0050 hours |
| Standard deviation (σ̂) | 1.1471 hours |
| Variance (σ̂²) | 1.3148 |
| Minimum | 1.0100 hours |
| Maximum | 5.0000 hours |
| Range | 3.9900 hours |
| 25th percentile (Q1) | 2.0100 hours |
| 75th percentile (Q3) | 4.0300 hours |
| IQR | 2.0200 hours |

### Normality Test

**Shapiro-Wilk Test**:
- Used to test if the data follows a normal distribution
- If p-value > 0.05: Data appears normally distributed
- If p-value ≤ 0.05: Data does not appear normally distributed

**Test Results**:
- Test statistic: 0.954974
- P-value: < 0.000001 (essentially 0)

**Interpretation**: The p-value is extremely small (< 0.000001), which means we **reject the null hypothesis** that the data follows a normal distribution. The bug fixing times **do NOT appear to be normally distributed**. However, due to the large sample size (n = 2,098), we can still use the Central Limit Theorem for inference about the mean.

### Point Estimation

**Point estimates** are single values used to estimate population parameters:

- **Point estimate of population mean (μ)**: Sample mean = **3.0125 hours**
  - This is our best estimate of the average time to fix a bug in the population
  
- **Point estimate of population standard deviation (σ)**: Sample std dev = **1.1471 hours**
  - This estimates the variability in bug fixing times

**Interpretation**: 
- We estimate that the average time to fix a bug is **3.01 hours**
- The standard deviation of bug fixing times is **1.15 hours**, indicating moderate variability
- The median (3.01 hours) is very close to the mean, suggesting the distribution is approximately symmetric

### Confidence Intervals

Confidence intervals provide a range of values within which we believe the true population parameter lies, with a specified level of confidence.

**Formula**: CI = x̄ ± t(α/2, n-1) × (s/√n)

Where:
- x̄ = sample mean
- t(α/2, n-1) = critical t-value
- s = sample standard deviation
- n = sample size

**90% Confidence Interval**:
- Critical t-value: t(0.05, 2097) ≈ 1.645
- Margin of error: ±0.0412 hours
- **CI: [2.9713, 3.0537] hours**
- Interpretation: We are 90% confident that the true population mean bug fixing time lies between 2.97 and 3.05 hours

**95% Confidence Interval**:
- Critical t-value: t(0.025, 2097) ≈ 1.960
- Margin of error: ±0.0491 hours
- **CI: [2.9634, 3.0616] hours**
- Interpretation: We are 95% confident that the true population mean bug fixing time lies between 2.96 and 3.06 hours

**99% Confidence Interval**:
- Critical t-value: t(0.005, 2097) ≈ 2.576
- Margin of error: ±0.0646 hours
- **CI: [2.9480, 3.0771] hours**
- Interpretation: We are 99% confident that the true population mean bug fixing time lies between 2.95 and 3.08 hours

**Key Observations**:
- As confidence level increases, the interval widens
- All intervals are quite narrow due to the large sample size (n = 2,098)
- The sample mean (3.0125 hours) is the center of all intervals
- The intervals are symmetric around the sample mean

### Central Limit Theorem (CLT) Demonstration

**Central Limit Theorem**: As sample size increases, the distribution of sample means approaches a normal distribution, regardless of the shape of the original population distribution.

**Key Points**:
1. The mean of sample means equals the population mean: μ(x̄) = μ
2. The standard deviation of sample means (standard error) is: σ(x̄) = σ/√n
3. The distribution becomes more normal as n increases

**Demonstration with Different Sample Sizes**:

| Sample Size (n) | Mean of Sample Means | Std of Sample Means | Theoretical Std (σ/√n) |
|----------------|---------------------|-------------------|----------------------|
| 10 | ≈ 3.01 | ≈ 0.36 | 0.36 |
| 30 | ≈ 3.01 | ≈ 0.21 | 0.21 |
| 50 | ≈ 3.01 | ≈ 0.16 | 0.16 |
| 100 | ≈ 3.01 | ≈ 0.11 | 0.11 |

**Observations**:
- The mean of sample means remains close to the population mean (3.01 hours)
- The standard deviation of sample means decreases as sample size increases
- The distribution of sample means becomes more normal with larger sample sizes
- This demonstrates the CLT in action, even though the original data is not normally distributed

---

## Key Insights and Conclusions

### 1. Binomial Distribution (Museum Visitors)

**Key Findings**:
- The probability that all 10 visitors buy souvenirs is **10.74%** - relatively low despite an 80% success rate
- The probability that at most 7 visitors buy is **32.22%**
- On average, we expect **8 visitors** to buy souvenirs per group of 10
- The standard deviation is **1.265 visitors**, indicating moderate variability

**Business Implications**:
- Even with an 80% purchase rate, it's unlikely that every visitor will buy
- The museum can expect approximately 8 out of 10 visitors to make purchases
- There's a 67.78% chance that 8 or more visitors will buy, which is good for business

### 2. Continuous Data Analysis (Bug Fixing Times)

**Key Findings**:
- Average bug fixing time is **3.01 hours**
- The data does NOT follow a normal distribution (Shapiro-Wilk p < 0.000001)
- However, with 95% confidence, the true population mean lies between **2.96 and 3.06 hours**
- The Central Limit Theorem holds: sample means approach normal distribution as sample size increases, even when the original data is not normal

**Practical Implications**:
- Project managers can use 3.01 hours as an estimate for planning bug fixes
- The confidence intervals provide a range for more conservative estimates (2.96-3.06 hours at 95% confidence)
- The CLT allows us to use normal distribution methods for inference about the mean, even though the original data isn't normally distributed
- The IQR of 2.02 hours (Q1=2.01, Q3=4.03) shows that 50% of bugs take between 2 and 4 hours to fix

### 3. Statistical Concepts Demonstrated

✓ **Binomial Distribution**: Discrete probability distribution for binary outcomes with fixed number of trials  
✓ **Normal Distribution**: Continuous probability distribution, often used as an approximation  
✓ **Central Limit Theorem**: Fundamental theorem showing sample means become normally distributed  
✓ **Point Estimation**: Using sample statistics (mean, std dev) to estimate population parameters  
✓ **Confidence Intervals**: Range estimates that provide uncertainty quantification around point estimates  

---

## Recommendations

1. **For the Museum Problem**:
   - Plan inventory based on expecting 8 purchases per 10 visitors
   - Consider the 32.22% probability of ≤7 purchases when planning stock levels
   - The 10.74% chance of all visitors buying suggests keeping extra inventory is prudent

2. **For Bug Fixing Times**:
   - Use 2.80 hours as the baseline estimate for project planning
   - Consider the 95% confidence interval (2.75-2.85 hours) for more conservative estimates
   - The CLT allows use of normal distribution methods for further analysis

3. **General Statistical Practice**:
   - Always verify assumptions before applying statistical methods
   - Use confidence intervals to communicate uncertainty
   - Leverage the CLT when working with sample means from large samples

---

## Appendix: Formulas Used

### Binomial Distribution

**Probability Mass Function**:
P(X = k) = C(n,k) × p^k × (1-p)^(n-k)

Where:
- C(n,k) = n! / (k! × (n-k)!) is the binomial coefficient
- n = number of trials
- k = number of successes
- p = probability of success

**Cumulative Distribution Function**:
P(X ≤ k) = Σ P(X = i) for i = 0 to k

**Expected Value**: E(X) = n × p  
**Variance**: Var(X) = n × p × (1-p)  
**Standard Deviation**: σ = √(n × p × (1-p))

### Confidence Intervals

**For Population Mean (when σ is unknown)**:
CI = x̄ ± t(α/2, n-1) × (s/√n)

Where:
- x̄ = sample mean
- t(α/2, n-1) = critical t-value from t-distribution
- s = sample standard deviation
- n = sample size
- α = 1 - confidence level

### Central Limit Theorem

**Mean of Sample Means**: μ(x̄) = μ  
**Standard Error**: σ(x̄) = σ/√n

Where:
- μ = population mean
- σ = population standard deviation
- n = sample size

---

*Report generated for comprehensive statistical analysis covering binomial distribution, normal distribution, CLT, point estimation, and confidence intervals.*

