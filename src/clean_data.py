import pandas as pd
from pathlib import Path
#prepare input and output files
base_dir = Path(__file__).resolve().parent.parent
input_file = base_dir / "data"/"raw"/"SuperStoreOrders.csv"
output_file = base_dir / "data"/"processed"/"SuperStoreOrders_cleaned.csv"
output_file.parent.mkdir(parents=True, exist_ok=True)
#show original dataset
df = pd.read_csv(input_file)
print("original dataset:")
print("rows", df.shape[0], "columns", df.shape[1])
#clean columns names
df.columns=df.columns.str.strip().str.lower().str.replace(" ", "_")
#remove duplicates
df=df.drop_duplicates()
#convert order_date from str to datetime
df["order_date"]=pd.to_datetime(df["order_date"],errors="coerce")
#convert numeric columns
numeric_cols=["sales","quantity","discount","profit"]
for col in numeric_cols:
    df[col]=pd.to_numeric(df[col],errors="coerce")
#remove rows missing essential information
df=df.dropna(subset=["order_id","order_date","customer_name","sales","quantity","discount","profit"])
#fill missing values by null
categorical_cols=["customer_name","region","category","sub_category"]
for col in categorical_cols:
    df[col]=df[col].fillna("null")
#fill missing quatity and discount with their median
for column in ["quantity","discount"]:
    df[column]=df[column].fillna(df[column].median()) 
#remove uuneccsary spaces from text
for column in categorical_cols:
    df[column]=df[column].str.strip()
#show cleaned dataset
print("cleaned dataset:")
print("rows", df.shape[0], "columns", df.shape[1])
#show the missing values of the cleaned dataset
print("\n missing values after cleaning:")
print(df.isnull().sum())
#show duplicated rows of the cleaned dataset
print("\n duplicated rows after cleaning:")
print(df.duplicated().sum())
#show its info
print("\n dataset infos after cleaning:")
print(df.info())
#save the cleaned dataset
df.to_csv(output_file, index=False)
print(f"\n Cleaned dataset saved to {output_file}")