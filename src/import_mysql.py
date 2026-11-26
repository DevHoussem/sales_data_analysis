import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, URL, text

# Project paths
base_dir = Path(__file__).resolve().parent.parent
csv_file = base_dir / "data" / "processed" / "superStore_clean.csv"
# Database connection
conn_url=URL.create(
    "mysql+pymysql",
    username="root",
    password="",
    host="localhost",
    port=3306,
    database="sales_analytics")
engine=create_engine(conn_url)
try:
    df=pd.read_csv(csv_file)
    #prepare date column
    df["order_date"]=pd.to_datetime(df["order_date"],errors="coerce").dt.date
    #select database columns
    col=["order_id","order_date","customer_name","region","category","sub_category","sales","quantity","discount","profit"]
    df=df[col]
    #insert data into database with replacing imported records
    with engine.begin() as conn:
        conn.execute(text("DELETE FROM sales_analytics"))
        df.to_sql(name="sales",
                  conn=conn,
                  if_exists="append",
                  index=False  
                )
        print("data imported successfully")
        print("rows imported:", df.shape[0])
except Exception as e:
    print("Error importing data:", e)
finally:
    engine.dispose()