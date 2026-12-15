from pathlib import Path
import urllib.request
ROOT=Path(__file__).resolve().parent
data=ROOT/"data"; data.mkdir(exist_ok=True)
file=data/"Online Retail.xlsx"
url="https://archive.ics.uci.edu/ml/machine-learning-databases/00352/Online%20Retail.xlsx"
if not file.exists():
 print("Downloading official UCI Online Retail dataset...")
 urllib.request.urlretrieve(url,file)
print(f"Dataset ready: {file} ({file.stat().st_size:,} bytes)")
