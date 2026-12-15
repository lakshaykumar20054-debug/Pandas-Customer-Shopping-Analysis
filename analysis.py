import pandas as pd
import numpy as np

# Run: python analysis.py
# Install dependencies: pip install pandas numpy matplotlib

df = pd.read_csv("customer_shopping.csv")
print("Shape:", df.shape)
print("\nTypes:\n", df.dtypes)
print("\nMissing values:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

numeric = df.select_dtypes(include=np.number)
print("\nDescriptive statistics:\n", numeric.describe().round(2))
if "category" in df.columns:
    metric = "price" if "price" in df.columns else "quantity"
    print("\nCategory summary:\n", df.groupby("category")[metric].agg(["count", "mean", "sum"]).round(2))
if "customer_id" in df.columns:
    print("\nCustomer spend:\n", df.groupby("customer_id")["price"].sum().sort_values(ascending=False).head(10))
print("\nAnalysis complete. Interpret findings in the README before making recommendations.")
