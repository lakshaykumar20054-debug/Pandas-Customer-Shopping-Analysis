from pathlib import Path
import pandas as pd

source = Path("data/Online Retail.xlsx")
if not source.exists():
    raise FileNotFoundError("Download the UCI Online Retail.xlsx workbook first: https://archive.ics.uci.edu/dataset/352/online+retail")
df = pd.read_excel(source)
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
df["IsCancellation"] = df["InvoiceNo"].astype("string").str.startswith("C", na=False)
df["Sales"] = df["Quantity"] * df["UnitPrice"]
sales = df.loc[(~df.IsCancellation) & (df.Quantity > 0) & (df.UnitPrice > 0) & df.CustomerID.notna() & df.InvoiceDate.notna()].copy()
sales["CustomerID"] = sales["CustomerID"].astype("int64").astype("string")
snapshot = sales.InvoiceDate.max().normalize() + pd.Timedelta(days=1)
rfm = sales.groupby("CustomerID").agg(
 Recency=("InvoiceDate", lambda s: (snapshot-s.max().normalize()).days),
 Frequency=("InvoiceNo","nunique"), Monetary=("Sales","sum")
).reset_index()
rfm["R"] = pd.qcut(rfm.Recency.rank(method="first"),4,labels=[4,3,2,1]).astype(int)
rfm["F"] = pd.qcut(rfm.Frequency.rank(method="first"),4,labels=[1,2,3,4]).astype(int)
rfm["M"] = pd.qcut(rfm.Monetary.rank(method="first"),4,labels=[1,2,3,4]).astype(int)
rfm["RFM_Score"] = rfm[["R","F","M"]].astype(str).agg("".join,axis=1)
Path("outputs").mkdir(exist_ok=True)
rfm.to_csv("outputs/customer_rfm_segments.csv",index=False)
print("Rows:",len(df),"Eligible transactions:",len(sales),"Customers:",len(rfm))