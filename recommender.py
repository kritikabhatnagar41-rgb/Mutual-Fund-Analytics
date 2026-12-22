
import pandas as pd
report = pd.read_csv("var_cvar_report.csv")
def recommend(risk):
    print(f"Risk: {risk} ke liye Top 3 Funds:")
    print(report[report['risk_grade']==risk].sort_values('Sharpe', ascending=False).head(3)[['Fund','Sharpe','VaR_95']])
recommend("Low")
recommend("Moderate")
recommend("High")
