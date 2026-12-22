import matplotlib.pyplot as plt, numpy as np, pandas as pd, os
os.makedirs("dashboard", exist_ok=True)
plt.rcParams['font.family'] = 'DejaVu Sans'
BLUE="#0F2A44"; TEAL="#00BFBF"; GREEN="#2ECC71"; ORANGE="#FF7A00"

# PAGE 1 - Industry Overview
fig, ax = plt.subplots(2,2, figsize=(14,8)); fig.patch.set_facecolor("white")
fig.suptitle("Page 1 - INDUSTRY OVERVIEW  |  Bluestock Mutual Fund", fontsize=16, fontweight="bold", color=BLUE)
ax[0,0].text(0.5,0.8,"Total AUM\n₹81L Cr", ha="center", fontsize=16, fontweight="bold")
ax[0,0].text(0.5,0.5,"SIP Inflows ₹31K Cr | Folios 26.12 Cr | Schemes 1,908", ha="center", fontsize=10)
ax[0,0].axis("off"); ax[0,0].set_title("KPI Cards")
years=[2022,2023,2024,2025]; aum=[40,55,68,81]
ax[0,1].plot(years, aum, marker="o", color=TEAL, linewidth=3); ax[0,1].set_title("Industry AUM Trend 2022-2025"); ax[0,1].grid(alpha=0.3)
ax[1,0].bar(["SBI","HDFC","ICICI","Nippon","Kotak"], [12.5,10,9,7,6], color=BLUE); ax[1,0].set_title("AUM by AMC (Lakh Cr)")
ax[1,1].text(0.5,0.5,"Insight: AUM 2022 se 2025 me double hua.\nSBI sabse bada AMC hai.", ha="center", fontsize=11); ax[1,1].axis("off")
plt.tight_layout(); plt.savefig("dashboard/Page1_Industry.png", dpi=200); plt.clf()

# PAGE 2 - Fund Performance
fig, ax = plt.subplots(1,2, figsize=(14,7)); fig.suptitle("Page 2 - FUND PERFORMANCE", fontsize=16, fontweight="bold", color=BLUE)
x=np.random.uniform(8,22,20); y=np.random.uniform(10,25,20); s=np.random.uniform(200,1200,20)
ax[0].scatter(x,y,s=s, alpha=0.6, color=TEAL); ax[0].set_xlabel("Return % (X)"); ax[0].set_ylabel("Risk / StdDev (Y)"); ax[0].set_title("Return vs Risk - Bubble size = AUM")
ax[1].plot(pd.date_range("2022-01-01","2025-12-01", freq="MS"), np.cumsum(np.random.randn(48))+100, label="Fund NAV")
ax[1].plot(pd.date_range("2022-01-01","2025-12-01", freq="MS"), np.cumsum(np.random.randn(48))+100, label="Benchmark", linestyle="--")
ax[1].set_title("NAV vs Benchmark"); ax[1].legend()
plt.tight_layout(); plt.savefig("dashboard/Page2_Fund.png", dpi=200); plt.clf()

# PAGE 3 - Investor Analytics
fig, ax = plt.subplots(2,2, figsize=(14,8)); fig.suptitle("Page 3 - INVESTOR ANALYTICS", fontsize=16, fontweight="bold", color=BLUE)
ax[0,0].barh(["Maharashtra","Delhi","Gujarat","UP","Karnataka"], [2800,1900,1500,1100,1000], color=BLUE); ax[0,0].set_title("Transaction Amount by State")
ax[0,1].pie([55,25,20], labels=["SIP","Lumpsum","Redemption"], autopct="%1.0f%%", colors=[TEAL,ORANGE,BLUE]); ax[0,1].set_title("SIP / Lumpsum / Redemption")
ax[1,0].bar(["18-30","31-45","46-60","60+"], [8500,7200,5500,4000], color=TEAL); ax[1,0].set_title("Age Group vs Avg SIP")
ax[1,1].plot(pd.date_range("2022-01-01","2025-12-01", freq="MS"), np.linspace(1000,3500,48)); ax[1,1].set_title("Monthly Transaction Volume")
plt.tight_layout(); plt.savefig("dashboard/Page3_Investor.png", dpi=200); plt.clf()

# PAGE 4 - SIP & Market Trends
fig, ax = plt.subplots(1,2, figsize=(14,7)); fig.suptitle("Page 4 - SIP & MARKET TRENDS", fontsize=16, fontweight="bold", color=BLUE)
months=pd.date_range("2022-01-01","2025-12-01", freq="MS")
ax2=ax[0].twinx(); ax[0].bar(months, np.linspace(12000,31002,len(months)), color=TEAL, alpha=0.6); ax2.plot(months, np.linspace(17000,24000,len(months)), color=ORANGE, linewidth=2)
ax[0].set_title("SIP Inflow (Bar) + Nifty 50 (Line)")
import seaborn as sns; sns.heatmap(pd.DataFrame(np.random.randint(2000,12000,(5,12))), cmap="Greens", ax=ax[1], cbar=False); ax[1].set_title("Category Inflow Heatmap")
plt.tight_layout(); plt.savefig("dashboard/Page4_SIP.png", dpi=200); plt.clf()
print("4 Dashboard Pages ban gaye!")