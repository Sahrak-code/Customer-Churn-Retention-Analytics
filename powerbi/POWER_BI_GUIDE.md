# Power BI Dashboard Guide

After running `python src/prepare_data.py`, open Power BI Desktop.

## Import these files
Use **Home → Get data → Text/CSV** and import:
- `data/processed/customers_clean.csv` (main table)
- `data/processed/churn_by_contract.csv`
- `data/processed/churn_by_internet_service.csv`
- `data/processed/churn_by_payment_method.csv`
- `data/processed/churn_by_tenure_group.csv`
- `data/processed/kpi_summary.csv`

For the first version, build all visuals from `customers_clean` and optionally use the aggregate files as separate validation tables. Set `ChurnFlag` to Whole number, `MonthlyCharges` and `TotalCharges` to Decimal number, and `tenure` to Whole number.

## Suggested DAX measures
```DAX
Total Customers = DISTINCTCOUNT(customers_clean[customerID])

Churned Customers = CALCULATE([Total Customers], customers_clean[Churn] = "Yes")

Retained Customers = CALCULATE([Total Customers], customers_clean[Churn] = "No")

Churn Rate % = DIVIDE([Churned Customers], [Total Customers], 0)

Monthly Revenue at Risk = CALCULATE(SUM(customers_clean[MonthlyCharges]), customers_clean[Churn] = "Yes")

Average Monthly Charge = AVERAGE(customers_clean[MonthlyCharges])
```
Format `Churn Rate %` as Percentage.

## Dashboard page layout
1. KPI cards: Total Customers, Churned Customers, Churn Rate %, Monthly Revenue at Risk.
2. Clustered column chart: Churn Rate % by Contract.
3. Bar chart: Churn Rate % by PaymentMethod.
4. Column chart: Churn Rate % by TenureGroup.
5. Donut chart: Customer count by Churn.
6. Slicers: Contract, InternetService, PaymentMethod, SeniorCitizen, PaperlessBilling.
7. Detail table: customerID, tenure, Contract, MonthlyCharges, TotalCharges, Churn.

Use a consistent theme, descriptive titles, and enable interactions between slicers and charts. Save the report as `Customer_Churn_Dashboard.pbix` in this `powerbi` folder. The PBIX file is created in Power BI Desktop; this starter package supplies the data, measures and layout instructions rather than a prebuilt PBIX.
