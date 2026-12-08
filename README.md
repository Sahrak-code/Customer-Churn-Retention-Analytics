# Customer Churn & Retention Intelligence Platform

An end-to-end portfolio project using **MySQL + Python + Streamlit + Power BI**. It analyzes the IBM Telco Customer Churn sample and explores customer retention opportunities.

## Included
- `download_data.py` — downloads the public IBM sample CSV.
- `src/prepare_data.py` — cleans data and creates Power BI-ready aggregate CSVs.
- `sql/` — MySQL schema and business analysis queries.
- `app.py` — interactive Streamlit application with filters, segment analysis, customer explorer, CSV export and a clearly labelled hypothetical retention simulator.
- `powerbi/POWER_BI_GUIDE.md` — dashboard build instructions and suggested DAX measures.

## Run on Windows
Open PowerShell in this folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python download_data.py
python src/prepare_data.py
streamlit run app.py
```

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again. You can also install packages with `py -m pip install -r requirements.txt`.

## MySQL
1. Open MySQL Workbench and run `sql/01_create_database_and_table.sql`.
2. Use **Table Data Import Wizard** to import `data/raw/Telco-Customer-Churn.csv` into `customer_churn_db.customers`.
3. Run `sql/02_business_analysis_queries.sql`.

If Workbench import has trouble with blank `TotalCharges` values, import the cleaned `data/processed/customers_clean.csv` into a staging table or use the cleaned file and map only the original source columns. The 11 blank `TotalCharges` values are converted to zero by the Python cleaning step because those records have zero tenure.

## Power BI
Follow `powerbi/POWER_BI_GUIDE.md`. Import the cleaned customer file and aggregate CSVs from `data/processed/` after running the Python preparation step.

## Dataset and limitations
Source: IBM's archived public sample repository: https://github.com/IBM/telco-customer-churn-on-icp4d/tree/master/data . It contains 7,043 rows and 21 original columns. The dataset is a fictional telecom customer snapshot, not a monthly time series. The retention simulator is an illustrative scenario, not a forecast and not evidence that a campaign causes customers to stay.
