
CREATE TABLE dim_fund (fund_id INTEGER PRIMARY KEY, scheme_name TEXT, amc TEXT, category TEXT);
CREATE TABLE dim_date (date_id TEXT PRIMARY KEY, date TEXT, year INTEGER, month INTEGER);
CREATE TABLE fact_nav (fund_id INTEGER, date_id TEXT, nav REAL, PRIMARY KEY(fund_id, date_id), FOREIGN KEY(fund_id) REFERENCES dim_fund(fund_id));
CREATE TABLE fact_transactions (txn_id INTEGER PRIMARY KEY, fund_id INTEGER, date_id TEXT, type TEXT, amount REAL, FOREIGN KEY(fund_id) REFERENCES dim_fund(fund_id));
CREATE TABLE fact_performance (fund_id INTEGER PRIMARY KEY, return_1y REAL, expense_ratio REAL, FOREIGN KEY(fund_id) REFERENCES dim_fund(fund_id));
CREATE TABLE fact_aum (fund_id INTEGER, date_id TEXT, aum REAL, PRIMARY KEY(fund_id, date_id), FOREIGN KEY(fund_id) REFERENCES dim_fund(fund_id));
