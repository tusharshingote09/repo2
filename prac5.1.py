
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Loading the dataset
penguins_data = pd.read_csv("C:\\Users\\TUSHAR\\Downloads\\penguins_size.csv")

# Selecting required columns
penguins_data = penguins_data[['species', 'culmen_length_mm']]


# First histogram
sns.histplot(data=penguins_data, x=penguins_data["culmen_length_mm"])

# Provide some additional details for the chart
plt.figure(figsize=(12, 6))
ax = sns.histplot(data=penguins_data, x=penguins_data["culmen_length_mm"])
ax.set_xlabel('Culmen Length in mm', fontsize=15)
ax.set_ylabel('Count of records', fontsize=15)
ax.set_title('Univariate analysis of Culmen Length', fontsize=20)
plt.show()
