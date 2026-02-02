import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

houseprices_data = pd.read_csv("C:\\Users\\TUSHAR\\Downloads\\HousingPrices-Amsterdam-August-2021.csv")

sns.boxplot(data=houseprices_data, x=houseprices_data["Price"])

# Provide some additional details for the chart
plt.figure(figsize=(12, 6))

ax = sns.boxplot(data=houseprices_data, x=houseprices_data["Price"])
ax.set_xlabel('House Prices in millions', fontsize=15)
ax.set_title('Univariate analysis of House Prices', fontsize=20)

plt.ticklabel_format(style='plain', axis='x')
plt.show()

print(houseprices_data.describe())
