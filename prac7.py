import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.datasets import load_diabetes, load_iris
from scipy import stats

# Set seaborn style and figure resolution
sns.set(style="whitegrid")
plt.rcParams["figure.dpi"] = 100

# Load Diabetes dataset
print("\n=== Diabetes Dataset ===")
diabetes = load_diabetes(as_frame=True)
df_diabetes = diabetes.frame

# Compute correlation matrix
corr_diabetes = df_diabetes.corr()
print("Top 5 Features Correlated with 'target':\n",
      corr_diabetes['target'].abs().sort_values(ascending=False)[1:6])

# Plot correlation heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(corr_diabetes, annot=True, fmt=".2f", cmap='coolwarm', linewidths=0.5)
plt.title("Correlation Heatmap - Diabetes Dataset")
plt.tight_layout()
plt.savefig("heatmap_diabetes.png")
plt.show()

# Scatter plot: Age vs BMI
sns.scatterplot(x="age", y="bmi", data=df_diabetes)
plt.title("Diabetes Dataset: Age vs BMI")
plt.show()

# Pearson correlation
r, p = stats.pearsonr(df_diabetes['age'], df_diabetes['bmi'])
print(f"Pearson correlation between 'age' and 'bmi': r={r:.3f}, p={p:.3e}")

# === Spearman Correlation - Diabetes Dataset ===
print("\n=== Spearman Correlation - Diabetes Dataset ===")
spearman_corr = df_diabetes.corr(method='spearman')

plt.figure(figsize=(10, 8))
sns.heatmap(spearman_corr, annot=True, fmt=".2f", cmap="viridis", linewidths=0.5)
plt.title("Spearman Correlation Heatmap - Diabetes Dataset")
plt.tight_layout()
plt.savefig("heatmap_spearman_diabetes.png")
plt.show()
