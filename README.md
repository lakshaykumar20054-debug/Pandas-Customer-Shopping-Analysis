# Customer Shopping & RFM Analysis (Pandas)

**Tools:** Python, Pandas, NumPy, Matplotlib (optional).

## Genuine dataset
Uses the UCI Machine Learning Repository **Online Retail** dataset (541,909 historical transaction lines, 1 Dec 2010–9 Dec 2011), CC BY 4.0. DOI: https://doi.org/10.24432/C5BW33. The data represents a UK-based online retailer; it is not a general/global consumer survey.

The tracked `customer_shopping.csv` is synthetic practice data and is not used for results. Run `python prepare_data.py` to download the official UCI workbook into `data/`.

## Run
```bash
python -m pip install -r requirements.txt
python prepare_data.py
python analysis.py
```

## Analysis
- Customer Recency, Frequency and Monetary value (RFM)
- Quartile-based R/F/M scores and customer segments
- Top customers by historical revenue
- Data quality and cancellation handling

CustomerID is missing for some transactions. RFM includes only positive, non-cancelled transactions with a known CustomerID. The dataset covers a historical period ending in 2011; do not describe the results as current customer behaviour.
