USE customer_churn_db;

-- 1. Overall churn KPIs
SELECT COUNT(*) AS total_customers,
       SUM(Churn='Yes') AS churned_customers,
       ROUND(100*AVG(Churn='Yes'),2) AS churn_rate_pct
FROM customers;

-- 2. Churn by contract type
SELECT Contract, COUNT(*) AS customers, SUM(Churn='Yes') AS churned,
       ROUND(100*AVG(Churn='Yes'),2) AS churn_rate_pct
FROM customers GROUP BY Contract ORDER BY churn_rate_pct DESC;

-- 3. Churn by payment method
SELECT PaymentMethod, COUNT(*) AS customers,
       ROUND(100*AVG(Churn='Yes'),2) AS churn_rate_pct
FROM customers GROUP BY PaymentMethod ORDER BY churn_rate_pct DESC;

-- 4. Churn by tenure group
SELECT CASE WHEN tenure<=12 THEN '0-12 months'
            WHEN tenure<=24 THEN '13-24 months'
            WHEN tenure<=48 THEN '25-48 months' ELSE '49-72 months' END AS tenure_group,
       COUNT(*) AS customers, ROUND(100*AVG(Churn='Yes'),2) AS churn_rate_pct
FROM customers GROUP BY tenure_group ORDER BY MIN(tenure);

-- 5. Monthly revenue at risk from churned customers
SELECT ROUND(SUM(MonthlyCharges),2) AS monthly_revenue_at_risk
FROM customers WHERE Churn='Yes';

-- 6. Customer segments with high churn
SELECT Contract, InternetService, COUNT(*) AS customers,
       SUM(Churn='Yes') AS churned,
       ROUND(100*AVG(Churn='Yes'),2) AS churn_rate_pct,
       ROUND(AVG(MonthlyCharges),2) AS avg_monthly_charge
FROM customers GROUP BY Contract, InternetService
HAVING COUNT(*) >= 30 ORDER BY churn_rate_pct DESC;

-- 7. Rank customers by monthly charge among churned customers (window function)
SELECT customerID, Contract, tenure, MonthlyCharges,
       DENSE_RANK() OVER (ORDER BY MonthlyCharges DESC) AS charge_rank
FROM customers WHERE Churn='Yes' LIMIT 25;
