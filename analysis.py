from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "data" / "Online Retail.xlsx"
OUT = ROOT / "outputs"
if not SOURCE.exists():
    raise FileNotFoundError("Run python prepare_data.py first to download the official UCI workbook.")

df = pd.read_excel(SOURCE, engine="openpyxl")
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
df["IsCancellation"] = df["InvoiceNo"].astype("string").str.startswith("C", na=False)
df["Sales"] = df["Quantity"] * df["UnitPrice"]
eligible = df.loc[(~df["IsCancellation"]) & (df["Quantity"] > 0) &
                  (df["UnitPrice"] > 0) & df["CustomerID"].notna() &
                  df["InvoiceDate"].notna()].copy()
eligible["CustomerID"] = eligible["CustomerID"].astype("int64").astype("string")
snapshot = eligible["InvoiceDate"].max().normalize() + pd.Timedelta(days=1)

rfm = eligible.groupby("CustomerID").agg(
    Recency=("InvoiceDate", lambda s: (snapshot - s.max().normalize()).days),
    Frequency=("InvoiceNo", "nunique"),
    Monetary=("Sales", "sum")
).reset_index()
rfm["R_Score"] = pd.qcut(rfm["Recency"].rank(method="first"), 4, labels=[4, 3, 2, 1]).astype(int)
rfm["F_Score"] = pd.qcut(rfm["Frequency"].rank(method="first"), 4, labels=[1, 2, 3, 4]).astype(int)
rfm["M_Score"] = pd.qcut(rfm["Monetary"].rank(method="first"), 4, labels=[1, 2, 3, 4]).astype(int)
rfm["RFM_Score"] = rfm[["R_Score", "F_Score", "M_Score"]].astype(str).agg("".join, axis=1)

def segment(row):
    if row.R_Score >= 3 and row.F_Score >= 3 and row.M_Score >= 3:
        return "Champions"
    if row.R_Score >= 3 and row.F_Score >= 2:
        return "Loyal / Recent"
    if row.R_Score <= 2 and row.F_Score >= 3:
        return "At Risk"
    if row.R_Score == 1:
        return "Lost / Inactive"
    return "Potential"

rfm["Segment"] = rfm.apply(segment, axis=1)
OUT.mkdir(exist_ok=True)
rfm.sort_values("Monetary", ascending=False).to_csv(OUT / "customer_rfm_segments.csv", index=False)
rfm.groupby("Segment").agg(
    Customers=("CustomerID", "nunique"),
    Avg_Recency_Days=("Recency", "mean"),
    Avg_Frequency=("Frequency", "mean"),
    Revenue=("Monetary", "sum")
).to_csv(OUT / "rfm_segment_summary.csv")
print(f"Source rows: {len(df):,}; eligible transaction lines: {len(eligible):,}; customers: {len(rfm):,}")
print(rfm["Segment"].value_counts().to_string())
print(f"RFM outputs saved in: {OUT.resolve()}")
