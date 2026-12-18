# Customer Churn & Retention Analytics

An end-to-end data analytics project built using **Python, MySQL, Pandas, and Streamlit** to analyze customer churn patterns, identify high-risk customer segments, and understand potential revenue at risk.

The project uses the IBM Telco Customer Churn dataset containing 7,043 customer records.

## Project Objectives

- Analyze overall customer churn and retention.
- Identify customer segments with higher churn rates.
- Examine churn patterns across contract types, payment methods, and customer tenure.
- Calculate monthly revenue associated with churned customers.
- Present insights through an interactive Streamlit dashboard.
- Generate business recommendations to support customer retention.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data cleaning and preparation |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| MySQL | Database management and SQL analysis |
| Streamlit | Interactive dashboard |
| GitHub | Project version control and documentation |

## Project Structure

```text
Customer_Churn_Retention_Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│
├── sql/
│   ├── 01_create_database_and_table.sql
│   ├── 02_business_analysis_queries.sql
│   └── results/
│       ├── 01_overall_churn_kpis.csv
│       ├── 02_churn_by_contract.csv
│       ├── 03_churn_by_payment_method.csv
│       ├── 04_churn_by_tenure.csv
│       ├── 05_monthly_revenue_at_risk.csv
│       ├── 06_high_churn_segments.csv
│       └── 07_top_churned_customers.csv
│
├── src/
│   └── prepare_data.py
│
├── app.py
├── download_data.py
├── requirements.txt
└── README.md
```

## Key Business Metrics

| Metric | Result |
|---|---:|
| Total Customers | 7,043 |
| Churned Customers | 1,869 |
| Retained Customers | 5,174 |
| Churn Rate | 26.54% |
| Monthly Revenue at Risk | $139,130.85 |
| Average Monthly Charge | $64.76 |

*Monthly revenue at risk represents the combined monthly charges of customers who have churned in the dataset. It is an analytical estimate, not a forecast of actual future losses.*

## Python Data Processing

Python is used to:
- Load and inspect the raw customer dataset.
- Handle missing and inconsistent values.
- Prepare a cleaned customer dataset.
- Generate processed datasets for analysis.
- Calculate important business metrics.

## SQL Business Analysis

MySQL is used to store customer records and perform business analysis.

The project includes seven SQL analyses:

1. Overall customer churn KPIs.
2. Churn rate by contract type.
3. Churn rate by payment method.
4. Churn rate by customer tenure.
5. Monthly revenue at risk.
6. High-churn customer segments.
7. Ranking churned customers by monthly charges using a window function.

The exported query results are available in `sql/results/`.

## Streamlit Dashboard

The interactive application provides:
- Customer churn overview.
- Business KPI monitoring.
- Customer segment analysis.
- Interactive filters.
- Customer exploration.
- CSV export.
- A hypothetical retention scenario simulator.

The retention simulator is illustrative and does not represent a validated prediction model.

## How to Run the Project on Windows

### 1. Clone or download the repository

Open PowerShell inside the project folder.

### 2. Create a virtual environment

```powershell
py -m venv .venv
```

### 3. Activate the environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again.

### 4. Install dependencies

```powershell
py -m pip install -r requirements.txt
```

### 5. Download the dataset

```powershell
python download_data.py
```

### 6. Prepare the cleaned dataset

```powershell
python src/prepare_data.py
```

### 7. Launch the Streamlit application

```powershell
python -m streamlit run app.py
```

The application will open in your browser.

## MySQL Setup

1. Open MySQL Workbench.
2. Execute `sql/01_create_database_and_table.sql`.
3. Import `data/raw/Telco-Customer-Churn.csv` into `customer_churn_db.customers` using the Table Data Import Wizard.
4. Verify the imported customer records.
5. Execute `sql/02_business_analysis_queries.sql`.
6. Export the query results into the `sql/results/` folder.

**Note:** The database setup script drops and recreates the `customers` table. Use it carefully if you already have data in that table.

## Dataset Source

IBM Telco Customer Churn public sample dataset:

https://github.com/IBM/telco-customer-churn-on-icp4d/tree/master/data

The dataset contains 7,043 fictional telecom customer records and 21 original columns.

## Project Limitations

- The dataset is a customer snapshot, not a monthly time-series dataset.
- Churn patterns show associations and do not establish the exact reasons individual customers leave.
- The retention simulator is hypothetical and is not a machine-learning prediction model.
- Revenue at risk is calculated from the monthly charges of churned customers.

## Project Outcome

This project demonstrates practical skills in data cleaning, exploratory analysis, SQL querying, business KPI calculation, data visualization, and communicating customer retention insights.