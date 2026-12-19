# Data Dictionary - Mutual Fund Analytics
## dim_fund
- fund_id (PK): Unique fund ID
- scheme_name: Scheme name
- amc: AMC name
- category: Equity/Debt etc
## dim_date
- date_id (PK): Date YYYY-MM-DD
- year, month
## fact_nav
- fund_id (FK), date_id, nav > 0
## fact_transactions
- txn_id (PK), fund_id, date_id, type (SIP/Lumpsum/Redemption), amount > 0
## fact_performance
- fund_id (PK), return_1y, expense_ratio (0.1 - 2.5)
## fact_aum
- fund_id, date_id, aum
Source: Data/ folder, cleaned in data/processed/
