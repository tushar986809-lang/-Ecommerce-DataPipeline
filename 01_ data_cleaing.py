import pandas as pd
import numpy as np

df = pd.read_csv(r"P:\Tushar\Downloads\messy_ecommerce_sales_data.csv")

# Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Clean Price
def clean_price(x):
    try:
        x = str(x).replace("$", "").replace("abd", "").replace("four hundred", "400")
        return float(x)
    except:
        return np.nan

df["price"] = df["price"].apply(clean_price)

# Convert Quantity to numeric
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
df.loc[df["quantity"] <= 0, "quantity"] = np.nan
df["quantity"] = df["quantity"].fillna(1).astype(int)

# Handle missing Price
df["price"] = df["price"].fillna(df["price"].median())

# Clean text fields
for col in ["customer_name", "product", "category", "payment_method", "status"]:
    if col in df.columns:
        df[col] = df[col].astype(str).str.strip().str.title()

# Fix Date
if "order_date" in df.columns:
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

# Recalculate Total
df["total"] = df["quantity"] * df["price"]

# Handle outliers (IQR method)
Q1 = df["price"].quantile(0.25)
Q3 = df["price"].quantile(0.75)
IQR = Q3 - Q1
upper_limit = Q3 + 3*IQR
lower_limit = Q1 - 3*IQR

df.loc[df["price"] > upper_limit, "price"] = df["price"].median()
df.loc[df["price"] < lower_limit, "price"] = df["price"].median()

df["total"] = df["quantity"] * df["price"]

# Drop duplicates
df = df.drop_duplicates(subset=["order_id"])

print(df.head(10))
print("\nDataset cleaned successfully!")



from sqlalchemy import create_engine

engine = create_engine("mysql+pymysql://root:laddu143@localhost:3306/ecommerce")

df.to_sql("sales_data", con=engine, if_exists="replace", index=False)

print("Data pushed to MySQL successfully!")
