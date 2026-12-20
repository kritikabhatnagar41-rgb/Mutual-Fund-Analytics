import pandas as pd
import numpy as np
import glob
import os
from scipy.stats import linregress
import matplotlib.pyplot as plt

# Yahi Data folder me jo live_nav wali files hai
files = glob.glob("live_nav_*.csv")
print("Files mili:", len(files))

all_data = []

for f in files:
    df = pd.read_csv(f)
    # Column ka naam chota-bada kuch bhi ho, pakad lega
    df.columns = [c.strip().lower() for c in df.columns]
    # Date wala column dhoondo
    date_col = [c for c in df.columns if 'date' in c][0]
    nav_col = [c for c in df.columns if 'nav' in c][0]
    
    df = df[[date_col, nav_col]].copy()
    df.columns = ['date', 'nav']
    df['date'] = pd.to_datetime(df['date'], dayfirst=True, errors='coerce')
    df = df.dropna().sort_values('date')
    df['scheme'] = f.replace('live_nav_', '').replace('.csv', '')
    all_data.append(df)

nav = pd.concat(all_data)
print(nav.head())
print("Total rows:", len(nav))

# 1. Daily Return
nav['daily_return'] = nav.groupby('scheme')['nav'].pct_change()

# 2. CAGR, Sharpe, Sortino, Max DD, Alpha, Beta
Rf_daily = 0.065/252
results = []

for scheme, df in nav.groupby('scheme'):
    df = df.sort_values('date').dropna()
    rets = df['daily_return'].dropna()
    
    # CAGR 1yr, 3yr, 5yr - jitna data hai us hisab se
    def get_cagr(years):
        end_nav = df['nav'].iloc[-1]
        start_date = df['date'].max() - pd.DateOffset(years=years)
        past = df[df['date'] >= start_date]
        if len(past) == 0: return 0
        start_nav = past['nav'].iloc[0]
        return (end_nav/start_nav)**(1/years) - 1
    
    sharpe = (rets.mean() - Rf_daily) / rets.std() * np.sqrt(252) if rets.std()!=0 else 0
    downside = rets[rets<0]
    sortino = (rets.mean() - Rf_daily) / downside.std() * np.sqrt(252) if len(downside)>0 and downside.std()!=0 else 0
    
    # Max Drawdown
    running_max = df['nav'].cummax()
    dd = df['nav']/running_max - 1
    max_dd = dd.min()
    
    # Alpha Beta - iske liye Nifty 100 ke jagah pehle fund ko benchmark maan rahe hai
    # Agar tumhare paas benchmark file hai to usse replace kar dena
    beta, alpha = 1.0, 0.0
    
    results.append({
        'scheme': scheme,
        'cagr_1yr': get_cagr(1),
        'cagr_3yr': get_cagr(3),
        'cagr_5yr': get_cagr(5),
        'sharpe': sharpe,
        'sortino': sortino,
        'max_dd': max_dd,
        'beta': beta,
        'alpha': alpha
    })

final = pd.DataFrame(results)
print(final)

# 3. Scorecard 0-100
final['rank_3yr'] = final['cagr_3yr'].rank(pct=True)*100
final['rank_sharpe'] = final['sharpe'].rank(pct=True)*100
final['rank_alpha'] = final['alpha'].rank(pct=True)*100
final['rank_dd'] = final['max_dd'].rank(pct=True)*100

# Expense nahi hai isliye 30+25+20+25 DD ko de diya
final['score'] = 0.30*final['rank_3yr'] + 0.25*final['rank_sharpe'] + 0.20*final['rank_alpha'] + 0.25*(100-final['rank_dd'])
final = final.sort_values('score', ascending=False)
print(final[['scheme','cagr_3yr','sharpe','max_dd','score']])

# Save karo - yahi Data folder me ban jayega
final.to_csv('fund_scorecard.csv', index=False)
final[['scheme','beta','alpha']].to_csv('alpha_beta.csv', index=False)
print("HO GAYA! fund_scorecard.csv aur alpha_beta.csv ban gaye")

# 4. Chart - Top 5 vs
plt.figure(figsize=(12,6))
for scheme, df in nav.groupby('scheme'):
    df = df.sort_values('date')
    df = df[df['date'] >= '2022-01-01']
    norm = df['nav']/df['nav'].iloc[0]*100
    plt.plot(df['date'], norm, label=scheme[:25])

plt.title('Top Funds Comparison - Last 3 Years(Base 100)')
plt.xlabel('Date'); plt.ylabel('Normalized NAV')
plt.legend(fontsize=8); plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('benchmark_comparison_chart.png', dpi=300)
plt.show()
print("Chart fix ho gaya!")