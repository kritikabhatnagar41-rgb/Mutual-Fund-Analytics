import pandas as pd
import sqlite3
import os
import glob

os.makedirs("data/processed", exist_ok=True)

print("--- Files Load Ho Rahi Hai ---")
nav_file = glob.glob("Data/*02_nav_history.csv")[0]
trans_file = glob.glob("Data/*08_investor*")[0]
perf_file = glob.glob("Data/*07_scheme_performance*")[0]
fund_file = glob.glob("Data/*01_fund_master*")[0]

nav = pd.read_csv(nav_file)
trans = pd.read_excel(trans_file)
perf = pd.read_csv(perf_file)
fund = pd.read_csv(fund_file)
print("Sab load ho gayi!")

print("--- Cleaning ---")
nav.columns = [c.strip().lower() for c in nav.columns]
date_col = [c for c in nav.columns if 'date' in c][0]
nav[date_col] = pd.to_datetime(nav[date_col], errors='coerce')
nav = nav.dropna(subset=[date_col])
nav = nav.drop_duplicates()
nav_col = [c for c in nav.columns if 'nav' in c][0]
nav[nav_col] = nav[nav_col].ffill()
print("NAV Clean:", nav.shape)

trans.columns = [c.strip().lower() for c in trans.columns]
type_col = [c for c in trans.columns if 'type' in c or 'transaction' in c][0]
trans[type_col] = trans[type_col].astype(str).str.strip().str.title()
amt_col = [c for c in trans.columns if 'amount' in c][0]
trans = trans[trans[amt_col] > 0]
trans = trans.drop_duplicates()
print("Transactions Clean:", trans.shape)

perf.columns = [c.strip().lower() for c in perf.columns]
if 'expense_ratio' in perf.columns:
    perf = perf[(perf['expense_ratio'] >= 0.1) & (perf['expense_ratio'] <= 2.5)]
perf = perf.drop_duplicates()
print("Performance Clean:", perf.shape)

nav.to_csv("data/processed/nav_history_clean.csv", index=False)
trans.to_csv("data/processed/investor_transactions_clean.csv", index=False)
perf.to_csv("data/processed/scheme_performance_clean.csv", index=False)
print("Clean CSV Save Ho Gayi!")

print("--- Database Ban Raha Hai ---")
conn = sqlite3.connect("bluestock_mf.db")
cur = conn.cursor()
cur.execute("DROP TABLE IF EXISTS dim_fund")
cur.execute("DROP TABLE IF EXISTS fact_nav")
cur.execute("CREATE TABLE dim_fund (fund_id INTEGER PRIMARY KEY, scheme_name TEXT, amc TEXT, category TEXT)")
cur.execute("CREATE TABLE fact_nav (fund_id INTEGER, date_id TEXT, nav REAL)")

fund.columns = [c.strip().lower() for c in fund.columns]
for i, row in fund.iterrows():
    try:
        cur.execute("INSERT INTO dim_fund VALUES (?,?,?,?)", (i+1, str(row.iloc[1]), str(row.iloc[2]) if len(row)>2 else "", str(row.iloc[3]) if len(row)>3 else ""))
    except:
        pass

for _, row in nav.head(5000).iterrows():
    try:
        cur.execute("INSERT INTO fact_nav VALUES (?,?,?)", (1, str(row[date_col].date()), float(row[nav_col])))
    except:
        pass

conn.commit()
conn.close()
print("DATABASE BAN GAYA! bluestock_mf.db")
print("--- DAY 2 DONE ---")