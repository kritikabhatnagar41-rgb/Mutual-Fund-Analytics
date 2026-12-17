import pandas as pd, os, glob

BASE = os.path.dirname(__file__)
DATA = os.path.join(BASE, "Data")

def find(nam):
    f = glob.glob(os.path.join(DATA, "*" + nam + "*"))
    return f[0] if f else None

files = {"fund_master":"01_", "nav_history":"02_", "aum":"03_",
"sip":"04_", "category":"05_", "industry":"06_",
"performance":"07_", "transactions":"08_", "holdings":"09_", "benchmark":"10_"}

dfs = {}
for name, pat in files.items():
    path = find(pat)
    print("\n===", name, "===", path)
    df = pd.read_excel(path) if path.endswith(".xlsx") else pd.read_csv(path)
    dfs[name] = df
    print("Shape:", df.shape)
    print(df.dtypes)
    print(df.head(2))
    print("Missing values:\n", df.isnull().sum())

# Explore fund master
fund = dfs["fund_master"]
print("\n--- Fund Master Explore ---")
for col in fund.columns:
    print(col, "->", fund[col].nunique(), "unique")
    if "house" in col.lower() or "category" in col.lower() or "risk" in col.lower() or "sub" in col.lower():
        print(fund[col].value_counts().head(10))

# Validate AMFI codes
nav = dfs["nav_history"]
fund_codes = set(fund.iloc[:,0].astype(str))
nav_codes = set(nav.iloc[:,0].astype(str))
print("\nAMFI Validation:")
print("Fund master codes:", len(fund_codes))
print("NAV codes:", len(nav_codes))
print("Missing in NAV:", len(fund_codes - nav_codes))
print("Extra in NAV:", len(nav_codes - fund_codes))
print("\nData Quality Summary: Done - check missing values above")