import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
penguins_data = pd.read_csv("C:\\Users\\TUSHAR\\Downloads\\penguins_size.csv")

plt.figure(figsize=(12,6))

ax = sns.countplot(data=penguins_data, x=penguins_data['species'], palette='Set2')
ax.set_xlabel('Penguin Species', fontsize=15)
ax.set_ylabel('Count of records', fontsize=15)
ax.set_title('Univariate analysis of Penguin Species', fontsize=20)

plt.show()
