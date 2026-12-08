from pathlib import Path
import pandas as pd

RAW = Path("data/raw/Telco-Customer-Churn.csv")
OUT = Path("data/processed")
OUT.mkdir(parents=True, exist_ok=True)
if not RAW.exists():
    raise SystemExit("Dataset not found. Run: python download_data.py")

df = pd.read_csv(RAW)
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"].astype(str).str.strip(), errors="coerce")
df["TotalCharges"] = df["TotalCharges"].fillna(0)
df["ChurnFlag"] = df["Churn"].map({"Yes": 1, "No": 0}).astype(int)
df["TenureGroup"] = pd.cut(df["tenure"], bins=[-1, 12, 24, 48, 72], labels=["0-12 months", "13-24 months", "25-48 months", "49-72 months"])
df["MonthlyRevenueAtRisk"] = df["MonthlyCharges"] * df["ChurnFlag"]
df["CustomerStatus"] = df["Churn"].map({"Yes": "Churned", "No": "Retained"})
df.to_csv(OUT / "customers_clean.csv", index=False)

# Aggregate tables designed for Power BI import
for col, filename in [("Contract", "churn_by_contract.csv"), ("InternetService", "churn_by_internet_service.csv"), ("PaymentMethod", "churn_by_payment_method.csv"), ("TenureGroup", "churn_by_tenure_group.csv")]:
    agg = df.groupby(col, observed=False).agg(Customers=("customerID", "count"), Churned=("ChurnFlag", "sum"), MonthlyCharges=("MonthlyCharges", "sum")).reset_index()
    agg["ChurnRatePct"] = (agg["Churned"] / agg["Customers"] * 100).round(2)
    agg.to_csv(OUT / filename, index=False)

kpi = pd.DataFrame([{
    "TotalCustomers": len(df), "ChurnedCustomers": int(df.ChurnFlag.sum()),
    "RetainedCustomers": int((1-df.ChurnFlag).sum()),
    "ChurnRatePct": round(df.ChurnFlag.mean()*100, 2),
    "MonthlyRevenueAtRisk": round(df.loc[df.ChurnFlag.eq(1), "MonthlyCharges"].sum(), 2),
    "AverageMonthlyCharge": round(df.MonthlyCharges.mean(), 2),
}])
kpi.to_csv(OUT / "kpi_summary.csv", index=False)
print(f"Prepared {len(df):,} customer records in {OUT}")
print(kpi.to_string(index=False))
