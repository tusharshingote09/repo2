import pandas as pd

ms = pd.read_csv("C:\\Users\\Downloads\\marketing_sales_data.csv")
print(ms)

print("Shape of the dataset:", ms.shape)
num_rows, num_columns = ms.shape
print("Number of rows:", num_rows)
print("Number of columns:", num_columns)

print("Original column names:", ms.columns.tolist())

print(ms.iloc[:, 0])
print(ms.iloc[:, 1])
print(ms.iloc[:, [0, 1]])
print(ms.iloc[:, :-1])

print(ms.iloc[:, :3])

column_indexes = [i for i in range(len(ms.columns)) if i < 3]
print(ms.iloc[:, column_indexes])

print(ms['TV'])
print(ms[['Radio', 'Social Media']])

columns_to_select = [col for col in ms.columns if 'TV' in col]
print(ms[columns_to_select])

Radio_Sales_filter = ms[(ms['Radio'] > 20) & (ms['Sales'] > 300)]
print("Radio VS Sales Compound Conditional selection:")
print(Radio_Sales_filter)
