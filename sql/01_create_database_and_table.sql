CREATE DATABASE IF NOT EXISTS customer_churn_db;
USE customer_churn_db;

DROP TABLE IF EXISTS customers;
CREATE TABLE customers (
 customerID VARCHAR(20) PRIMARY KEY,
 gender VARCHAR(10), SeniorCitizen TINYINT, Partner VARCHAR(5), Dependents VARCHAR(5),
 tenure INT, PhoneService VARCHAR(30), MultipleLines VARCHAR(30), InternetService VARCHAR(30),
 OnlineSecurity VARCHAR(30), OnlineBackup VARCHAR(30), DeviceProtection VARCHAR(30),
 TechSupport VARCHAR(30), StreamingTV VARCHAR(30), StreamingMovies VARCHAR(30),
 Contract VARCHAR(30), PaperlessBilling VARCHAR(5), PaymentMethod VARCHAR(50),
 MonthlyCharges DECIMAL(10,2), TotalCharges DECIMAL(12,2), Churn VARCHAR(5)
);
-- Import data after running python download_data.py and opening MySQL Workbench:
-- Use Table Data Import Wizard on data/raw/Telco-Customer-Churn.csv.
-- Map all 21 source columns to this table. TotalCharges is numeric in this table;
-- if import rejects blank TotalCharges, import into a staging VARCHAR column first,
-- or use the cleaned data/processed/customers_clean.csv and omit derived columns.
