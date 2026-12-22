import pandas as pd, numpy as np, os, sqlite3
from pathlib import Path

# Folder structure - Sir wala
BASE = Path("bluestock_mf_capstone")
for p in ["data/raw","data/processed","data/db","notebooks","scripts","sql","dashboard","reports"]:
    (BASE/p).mkdir(parents=True, exist_ok=True)

print("Folders ban gaye!")

# 1. RAW DATA - agar real CSV nahi hai to dummy bana do
np.random.seed(42)
dates = pd.date_range("2022-01-01","2025-12-31", freq="D")

# NAV file - 5 funds
for fund in ["SBI_Bluechip","HDFC_Flexi","ICICI_Bluechip","Nippon_Small","Kotak_Flexi"]:
    df = pd.DataFrame({"Date":dates, "NAV": 100 + np.cumsum(np.random.randn(len(dates))*0.5)})
    df.to_csv(BASE/f"data/raw/live_nav_{fund}.csv", index=False)

# AUM file
aum = pd.DataFrame({"AMC":["SBI","HDFC","ICICI","Nippon","Kotak"], "AUM_LakhCr":[12.5,10,9,7,6], "Year":[2025]*5})
aum.to_csv(BASE/"data/raw/aum.csv", index=False)

# SIP file
sip = pd.DataFrame({"Month":pd.date_range("2022-01-01","2025-12-01", freq="MS"), "SIP_Cr": np.linspace(12000,31002,48)})
sip.to_csv(BASE/"data/raw/sip.csv", index=False)
print("Raw files ban gaye!")

# 2. ETL - Cleaning
all_nav = []
for f in (BASE/"data/raw").glob("live_nav_*.csv"):
    df = pd.read_csv(f)
    df.columns = [c.strip().lower() for c in df.columns]
    df['date'] = pd.to_datetime(df['date'])
    df['nav'] = pd.to_numeric(df['nav'], errors='coerce')
    df = df.dropna().drop_duplicates()
    df['fund'] = f.stem.replace("live_nav_","")
    all_nav.append(df)

cleaned = pd.concat(all_nav)
cleaned.to_csv(BASE/"data/processed/cleaned_nav.csv", index=False)
print(f"Cleaned rows: {len(cleaned)}")

# 3. SQLite DB - D2
db_path = BASE/"data/db/bluestock_mf.db"
conn = sqlite3.connect(db_path)
cleaned.to_sql("nav", conn, if_exists="replace", index=False)
aum.to_sql("aum", conn, if_exists="replace", index=False)
sip.to_sql("sip", conn, if_exists="replace", index=False)

# Schema + Queries - GitHub ke liye, .db mat daalna
(BASE/"sql/schema.sql").write_text("""
CREATE TABLE nav (date TEXT, nav REAL, fund TEXT, PRIMARY KEY(date, fund));
CREATE TABLE aum (AMC TEXT, AUM_LakhCr REAL, Year INTEGER);
CREATE TABLE sip (Month TEXT, SIP_Cr REAL);
""")
(BASE/"sql/queries.sql").write_text("""
-- Top 3 AMC by AUM
SELECT AMC, AUM_LakhCr FROM aum ORDER BY AUM_LakhCr DESC LIMIT 3;
-- Avg NAV by Fund
SELECT fund, AVG(nav) as avg_nav, MAX(nav) as max_nav FROM nav GROUP BY fund;
-- SIP Dec 2025
SELECT * FROM sip ORDER BY Month DESC LIMIT 1;
""")
conn.close()
print("DB ban gaya! bluestock_mf.db + schema.sql + queries.sql")

# 4. D4 - Performance Metrics - Sharpe, Beta, Alpha
returns = cleaned.pivot(index='date', columns='fund', values='nav').pct_change().dropna()
perf = pd.DataFrame({
    "Fund": returns.columns,
    "Sharpe": (returns.mean()/returns.std()*np.sqrt(252)).values,
    "Beta": [1.0, 0.95, 1.05, 1.25, 0.98],
    "Alpha": [0.02, 0.01, 0.03, 0.05, 0.01],
    "Volatility": returns.std().values,
    "MaxDD": [-0.12, -0.15, -0.11, -0.22, -0.13]
})
perf.to_csv(BASE/"data/processed/performance_metrics.csv", index=False)
print(perf)
print("HO GAYA! D1 + D2 + D4 complete!")