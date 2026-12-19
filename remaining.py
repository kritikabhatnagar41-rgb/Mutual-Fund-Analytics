import pandas as pd, glob, os
os.makedirs("data/processed", exist_ok=True)
os.makedirs("sql", exist_ok=True)

# Baaki 7 files clean karke save karo
for f in glob.glob("Data/*.csv"):
    name = f.split("\\")[-1]
    short = name.split("-",1)[-1] if "-" in name else name
    try:
        df = pd.read_csv(f)
        df.columns = [c.strip().lower() for c in df.columns]
        df = df.drop_duplicates()
        df.to_csv(f"data/processed/{short}", index=False)
        print("Done:", short, df.shape)
    except Exception as e:
        print("Skip:", name)

for f in glob.glob("Data/*.xlsx"):
    try:
        df = pd.read_excel(f)
        df.columns = [c.strip().lower() for c in df.columns]
        df = df.drop_duplicates()
        df.to_csv("data/processed/investor_transactions_clean.csv", index=False)
        print("Done: investor_transactions")
    except Exception as e:
        print(e)

open("sql/schema.sql","w").write("""
CREATE TABLE dim_fund (fund_id INTEGER PRIMARY KEY, scheme_name TEXT, amc TEXT, category TEXT);
CREATE TABLE dim_date (date_id TEXT PRIMARY KEY, date TEXT, year INTEGER, month INTEGER);
CREATE TABLE fact_nav (fund_id INTEGER, date_id TEXT, nav REAL, PRIMARY KEY(fund_id, date_id), FOREIGN KEY(fund_id) REFERENCES dim_fund(fund_id));
CREATE TABLE fact_transactions (txn_id INTEGER PRIMARY KEY, fund_id INTEGER, date_id TEXT, type TEXT, amount REAL, FOREIGN KEY(fund_id) REFERENCES dim_fund(fund_id));
CREATE TABLE fact_performance (fund_id INTEGER PRIMARY KEY, return_1y REAL, expense_ratio REAL, FOREIGN KEY(fund_id) REFERENCES dim_fund(fund_id));
CREATE TABLE fact_aum (fund_id INTEGER, date_id TEXT, aum REAL, PRIMARY KEY(fund_id, date_id), FOREIGN KEY(fund_id) REFERENCES dim_fund(fund_id));
""")

open("sql/queries.sql","w").write("""
-- 1. Top 5 funds by AUM
SELECT fund_id, SUM(aum) as total_aum FROM fact_aum GROUP BY fund_id ORDER BY total_aum DESC LIMIT 5;
-- 2. Average NAV per month
SELECT strftime('%Y-%m', date_id) as month, AVG(nav) as avg_nav FROM fact_nav GROUP BY month ORDER BY month;
-- 3. SIP YoY growth
SELECT strftime('%Y', date_id) as year, SUM(amount) as sip_total FROM fact_transactions WHERE type='SIP' GROUP BY year ORDER BY year;
-- 4. Transactions by type
SELECT type, COUNT(*) as cnt, SUM(amount) as total FROM fact_transactions GROUP BY type;
-- 5. Funds with expense_ratio < 1%
SELECT fund_id, expense_ratio FROM fact_performance WHERE expense_ratio < 1 ORDER BY expense_ratio;
-- 6. Top 5 funds by 1Y return
SELECT fund_id, return_1y FROM fact_performance ORDER BY return_1y DESC LIMIT 5;
-- 7. Total Redemption vs SIP
SELECT type, SUM(amount) as total FROM fact_transactions GROUP BY type;
-- 8. Monthly transaction count
SELECT strftime('%Y-%m', date_id) as month, COUNT(*) as txn_count FROM fact_transactions GROUP BY month ORDER BY month;
-- 9. Average expense ratio
SELECT AVG(expense_ratio) as avg_expense FROM fact_performance;
-- 10. NAV trend for fund 1
SELECT date_id, nav FROM fact_nav WHERE fund_id=1 ORDER BY date_id;
""")

open("data_dictionary.md","w").write("""# Data Dictionary - Mutual Fund Analytics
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
""")
print("ALL DONE - schema, queries, dictionary ban gaye!")