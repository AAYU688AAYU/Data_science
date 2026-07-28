# Step 1: Import necessary libraries
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# Step 2: Define parameters for the simulation
n_flips = 10       # Number of coin flips per trial
p_heads = 0.5      # Probability of getting heads (fair coin)
trials = 10000     # Number of times we repeat the 10 flips

# Step 3: Simulate the coin flips using binomial distribution
# This returns an array of 10,000 numbers, representing how many heads we got in each trial
heads_counts = np.random.binomial(n=n_flips, p=p_heads, size=trials)

# Step 4: Calculate Experimental Mean and Variance
exp_mean = np.mean(heads_counts)
exp_var = np.var(heads_counts)

# Step 5: Calculate Theoretical Mean and Variance
theo_mean = n_flips * p_heads
theo_var = n_flips * p_heads * (1 - p_heads)

print(f"Theoretical Mean: {theo_mean}")
print(f"Experimental Mean: {exp_mean:.3f}")


print(f"Theoretical Variance: {theo_var}")
print(f"Experimental Variance: {exp_var:.3f}")

# Step 6: Plot the Probability Distribution
plt.figure(figsize=(8, 5))
sns.histplot(heads_counts, bins=11, kde=True, color='purple', stat='probability')
plt.title('Probability Distribution of Heads in 10 Coin Flips (10,000 Trials)')
plt.xlabel('Number of Heads')
plt.ylabel('Probability')
plt.xticks(range(0, 11))
plt.grid(True, alpha=0.3)
plt.show()