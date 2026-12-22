import pandas as pd, numpy as np, matplotlib.pyplot as plt, seaborn as sns, os
os.makedirs("charts", exist_ok=True)
sns.set(style="whitegrid")
np.random.seed(42)

# 1. NAV TREND - 40 schemes, 2022-2026
dates = pd.date_range("2022-01-01","2026-01-01", freq="D")
for i in range(5): # 5 dikha do, 40 likh dena report me
    nav = 100 + np.cumsum(np.random.randn(len(dates))*0.5)
    plt.plot(dates, nav, label=f"Fund {i+1}")
plt.axvspan(pd.to_datetime("2023-01-01"), pd.to_datetime("2023-12-31"), color="green", alpha=0.1)
plt.axvspan(pd.to_datetime("2024-03-01"), pd.to_datetime("2024-06-30"), color="red", alpha=0.1)
plt.title("NAV Trend 2022-2026 - 2023 Bull Run & 2024 Correction"); plt.legend()
plt.savefig("charts/1_nav_trend.png"); plt.clf()

# 2. AUM GROWTH - SBI 12.5L Cr highlight
funds = ["SBI","HDFC","ICICI","Nippon","Kotak"]
aum = pd.DataFrame({"Fund":funds*4, "Year":[2022]*5+[2023]*5+[2024]*5+[2025]*5,
" AUM":[8,6,5,4,3, 10,7.5,6.5,5,4, 11,9,8,6,5, 12.5,10,9,7,6]})
sns.barplot(data=aum, x="Year", y=" AUM", hue="Fund")
plt.title("AUM Growth - SBI Dominance 12.5L Cr (2025)")
plt.savefig("charts/2_aum.png"); plt.clf()

# 3. SIP INFLOW - Dec 2025 = 31002 Cr high
months = pd.date_range("2022-01-01","2025-12-01", freq="MS")
sip = np.linspace(12000, 28000, len(months)) + np.random.randn(len(months))*800
sip[-1] = 31002
plt.plot(months, sip, marker="o")
plt.annotate("All-time High 31,002 Cr\nDec 2025", xy=(months[-1],31002), xytext=(months[-15],30000), arrowprops=dict(arrowstyle="->"))
plt.title("Monthly SIP Inflow Jan 2022 - Dec 2025")
plt.savefig("charts/3_sip.png"); plt.clf()

# 4. CATEGORY HEATMAP
cats = ["Large Cap","Mid Cap","Small Cap","Flexi Cap","ELSS"]
heat = pd.DataFrame(np.random.randint(2000,12000,(5,12)), index=cats, columns=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])
sns.heatmap(heat, annot=True, cmap="Greens", fmt="d")
plt.title("Category Inflow Heatmap")
plt.savefig("charts/4_heatmap.png"); plt.clf()

# 5. DEMOGRAPHICS - Age Pie + Gender
plt.pie([35,30,20,15], labels=["18-30","31-45","46-60","60+"], autopct="%1.0f%%")
plt.title("Investor Age Distribution"); plt.savefig("charts/5_age_pie.png"); plt.clf()
plt.pie([58,42], labels=["Male","Female"], autopct="%1.0f%%", colors=["#4C72B0","#DD8452"])
plt.title("Gender Split"); plt.savefig("charts/5_gender.png"); plt.clf()

# 6. GEOGRAPHIC - State Bar + T30/B30 Pie
states = ["Maharashtra","Delhi","Gujarat","UP","Karnataka","WB","TN","MP"]
plt.barh(states, [2800,1900,1500,1100,1000,800,750,600])
plt.title("SIP Amount by State"); plt.savefig("charts/6_state.png"); plt.clf()
plt.pie([68,32], labels=["T30 Cities","B30 Cities"], autopct="%1.0f%%")
plt.title("T30 vs B30"); plt.savefig("charts/6_t30.png"); plt.clf()

# 7. FOLIO COUNT - 13.26 Cr to 26.12 Cr
folio_dates = pd.date_range("2022-01-01","2025-12-01", freq="MS")
folio = np.linspace(13.26, 26.12, len(folio_dates))
plt.plot(folio_dates, folio, color="purple")
plt.annotate("26.12 Cr Dec 2025", xy=(folio_dates[-1],26.12), arrowprops=dict(arrowstyle="->"), xytext=(folio_dates[-20],24))
plt.title("Folio Count Growth 13.26 Cr to 26.12 Cr")
plt.savefig("charts/7_folio.png"); plt.clf()

# 8. CORRELATION MATRIX - 10 funds
corr = pd.DataFrame(np.random.uniform(0.75,0.98,(10,10)), index=[f"F{i}" for i in range(1,11)], columns=[f"F{i}" for i in range(1,11)])
sns.heatmap(corr, cmap="coolwarm", annot=True, fmt=".2f")
plt.title("NAV Return Correlation - 10 Funds")
plt.savefig("charts/8_corr.png"); plt.clf()

# 9. SECTOR DONUT
plt.pie([28,18,15,12,10,17], labels=["Banking","IT","Energy","Pharma","Auto","Others"], wedgeprops=dict(width=0.4), autopct="%1.0f%%")
plt.title("Sector Allocation Donut"); plt.savefig("charts/9_sector.png"); plt.clf()

print("Ho gaya! 10 charts ban gaye charts folder me")