import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data=pd.read_csv("Online Sales Data.csv",index_col=0)

#print(data.head())
df= data.copy()
# Missing values
#print(df.isnull().sum())

# Duplicates
print("Duplicates:", df.duplicated().sum())
# Example: Check for date parsing issues
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
print("Date parsing errors:", df['Date'].isnull().sum())

# Example: Check for date parsing issues
df=df.rename(columns={'Transaction ID':'TransactionID', 'Date':'Date', 'Product Category':'ProductCategory', 'Product Name':'ProductName', 'Units Sold':'UnitsSold', 'Unit Price':'UnitPrice', 'Total Revenue':'TotalRevenue', 'Region':'Region', 'Payment Method':'PaymentMethod'})
print(df.head())

# Example: Check for date parsing issues
#df.to_csv("D:\Ecommerce_data_analysis\work_files\ecommerce_sales_cleaned.csv", index=False)