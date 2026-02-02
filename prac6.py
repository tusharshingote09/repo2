
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
from statsmodels.formula.api import ols
from statsmodels.stats.multicomp import pairwise_tukeyhsd

# --- Data Loading and Inspection ---
# NOTE: Replace the path below with your file's location if it's not in the current directory
data = pd.read_csv("C:\\Users\\TUSHAR\\Downloads\\marketing_sales_data.csv")
print("--- First 5 rows of data ---")
print(data.head())

# --- Visualization (Boxplots) ---
# Boxplot for Sales vs. TV
plt.figure(figsize=(6, 4))
sns.boxplot(x="TV", y="Sales", data=data)
plt.title("Sales by TV Advertising Level")
plt.savefig("boxplot_sales_tv.png")
plt.close() # Close plot to prevent display issues

# Boxplot for Sales vs. Influencer
plt.figure(figsize=(6, 4))
sns.boxplot(x="Influencer", y="Sales", data=data)
plt.title("Sales by Influencer Category")
plt.savefig("boxplot_sales_influencer.png")
plt.close()

# --- Data Cleaning ---
data = data.dropna(axis=0)
print("\n--- Missing values check after dropna ---")
print(data.isnull().sum(axis=0))

# --- ANOVA / OLS Model Fitting ---
ols_formula = 'Sales ~ C(TV)'
OLS = ols(formula=ols_formula, data=data)
model = OLS.fit()

print("\n--- OLS Regression Results (Sales ~ C(TV)) ---")
print(model.summary())

# --- Model Diagnostic Plots ---
residuals = model.resid

# Histogram and Normal QQ Plot
fig, axes = plt.subplots(1, 2, figsize=(8, 4))
sns.histplot(residuals, ax=axes[0])
axes[0].set_xlabel("Residual Value")
axes[0].set_title("Histogram of Residuals")
sm.qqplot(residuals, line='s', ax=axes[1])
axes[1].set_title("Normal QQ Plot")
plt.tight_layout()
plt.savefig("residual_diagnostics_plots.png")
plt.close()

# Fitted Values vs. Residuals Scatter Plot
fig = sns.scatterplot(x=model.fittedvalues, y=model.resid)
fig.set_xlabel("Fitted Values")
fig.set_ylabel("Residuals")
fig.set_title("Fitted Values v. Residuals")
fig.axhline(0, color='red', linestyle='--')
plt.savefig("fitted_vs_residuals.png")
plt.close()

# --- ANOVA Table (Type 2) ---
print("\n--- ANOVA Table (Type 2) ---")
print(sm.stats.anova_lm(model, typ=2))

# --- Post-Hoc Test (Tukey HSD) ---
tukey_oneway = pairwise_tukeyhsd(endog=data["Sales"], groups=data["TV"])
print("\n--- Tukey-Kramer HSD Test Results ---")
print(tukey_oneway.summary())
tukey_oneway = pairwise_tukeyhsd(endog = data["Sales"], groups = data["TV"])
tukey_oneway.summary()
plt.show
tukey_oneway


# 1. Calculate Tukey HSD results
tukey_oneway = pairwise_tukeyhsd(endog = data["Sales"], groups = data["TV"])

# 2. Print the text summary table (what you already did)
print(tukey_oneway.summary())

# 3. Create the plot of simultaneous confidence intervals
tukey_oneway.plot_simultaneous(xlabel="Mean Sales Difference", ylabel="TV Category")
plt.title("Tukey HSD Simultaneous Comparison")

# 4. Display or save the plot
plt.savefig("tukey_simultaneous_plot.png")
# plt.show() # Use this if running locally
