import pandas as pd, numpy as np, matplotlib.pyplot as plt, os
os.makedirs("charts", exist_ok=True)
np.random.seed(42)

# Dummy NAV data - 40 schemes, 2022-2026
dates = pd.date_range("2022-01-01","2026-01-01", freq="D")
funds = [f"Fund_{i}" for i in range(1,41)]
nav_data = {}
for f in funds:
    nav_data[f] = 100 + np.cumsum(np.random.randn(len(dates))*0.8)
nav = pd.DataFrame(nav_data, index=dates)

# 1. VaR + CVaR
returns = nav.pct_change().dropna()
var_95 = returns.quantile(0.05)
cvar_95 = returns[returns <= var_95].mean()
# Sharpe ke hisab se risk grade
sharpe_all = (returns.mean()/returns.std()*np.sqrt(252))
risk_grade = pd.cut(sharpe_all, bins=3, labels=["Low","Moderate","High"])

report = pd.DataFrame({"Fund":funds, "VaR_95":var_95.values, "CVaR_95":cvar_95.values, "Sharpe":sharpe_all.values, "risk_grade":risk_grade.values})
report = report.sort_values("VaR_95")
report.to_csv("var_cvar_report.csv", index=False)
print(report.head(10))
print("VaR Report ban gaya!")

# 2. Rolling 90-day Sharpe - 5 key funds
plt.figure(figsize=(12,6))
for f in funds[:5]:
    rolling = returns[f].rolling(90).mean()/returns[f].rolling(90).std()*np.sqrt(252)
    plt.plot(rolling.index, rolling, label=f)
plt.title("Rolling 90-Day Sharpe - 5 Key Funds"); plt.legend(); plt.grid(alpha=0.3)
plt.savefig("rolling_sharpe_chart.png"); plt.clf()
print("Sharpe chart ban gaya!")

# 3. Cohort + SIP Continuity - Dummy investors
investors = pd.DataFrame({
    "investor": range(1,501),
    "first_year": np.random.choice([2022,2023,2024,2025], 500),
    "avg_sip": np.random.randint(2000,25000,500),
    "total_invested": np.random.randint(50000,1000000,500),
    "avg_gap_days": np.random.randint(28,45,500)
})
print(investors.groupby("first_year").agg(avg_SIP=("avg_sip","mean"), total=("total_invested","sum")))
investors["status"] = np.where(investors["avg_gap_days"]>35, "at-risk", "regular")
print(investors["status"].value_counts())
print(f"SIP Continuity Rate: {(investors['status']=='regular').mean()*100:.1f}%")

# 4. HHI - Sector concentration
sectors = ["Banking","IT","Energy","Pharma","Auto"]
weights = np.random.dirichlet(np.ones(5), size=10)
hhi = (weights**2).sum(axis=1)
print("HHI - High means concentrated:", hhi.round(3))

# 5. Recommender - isko alag file me bhi save karenge
with open("recommender.py","w") as f:
    f.write("""
import pandas as pd
report = pd.read_csv("var_cvar_report.csv")
def recommend(risk):
    print(f"Risk: {risk} ke liye Top 3 Funds:")
    print(report[report['risk_grade']==risk].sort_values('Sharpe', ascending=False).head(3)[['Fund','Sharpe','VaR_95']])
recommend("Low")
recommend("Moderate")
recommend("High")
""")
print("recommender.py ban gaya!")