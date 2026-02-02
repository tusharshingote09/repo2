
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Loading the dataset
penguins_data = pd.read_csv("C:\\Users\\TUSHAR\\Downloads\\penguins_size.csv")

# Group by species and count
penguins_group = penguins_data.groupby('species').count()

# Reset index
penguins_group = penguins_group.reset_index()

# Create a pie chart with colors
cols = ['g', 'b', 'r']
plt.pie(penguins_group["culmen_length_mm"], labels=penguins_group['species'], colors=cols)

# Add title
plt.title('Univariate Analysis of Species', fontsize=15)

# Show plot
plt.show()
