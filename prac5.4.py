import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

houseprices_data = pd.read_csv("C:\\Users\\TUSHAR\\Downloads\\HousingPrices-Amsterdam-August-2021.csv")

sns.boxplot(data=houseprices_data, x=houseprices_data["Price"])

# Print the table in the console
print(houseprices_data.describe())
