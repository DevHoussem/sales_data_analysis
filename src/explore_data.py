import pandas as pd
#print first 5 rows of the data
df=pd.read_csv('data/raw/SuperStoreOrders.csv')
print(df.head())
#dataset infos
print("\n dataset infos:")
print(df.info())
#display dimensions
print("\n dataset dimensions:")
print(df.shape)
#stistical summary
print("\n statistical summary:")
print(df.describe())
#missing values
print("\n missing values:")
print(df.isnull().sum())
#duplicated rows
print("\n duplicated rows:")
print(df.duplicated().sum())
#display unique values in categorical columns
print("\n category:")
print(df["category"].nunique())
print("\n region:")
print(df["region"].nunique())
print("\n sub_category:")
print(df["sub_category"].nunique())