from pathlib import Path
from urllib.request import urlretrieve

URL = "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"
OUT = Path("data/raw/Telco-Customer-Churn.csv")
OUT.parent.mkdir(parents=True, exist_ok=True)
if not OUT.exists():
    print("Downloading IBM Telco Customer Churn sample dataset...")
    urlretrieve(URL, OUT)
print(f"Dataset ready: {OUT.resolve()}")
