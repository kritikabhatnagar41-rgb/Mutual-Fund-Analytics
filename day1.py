import pandas as pd
import requests
import os
os.makedirs("data", exist_ok=True)
print("Day 1 Started")
funds = ["120503", "118834", "120716", "119551", "120505", "118550", "125354", "118699", "120465", "100008"]
all_data = []
for code in funds:
    try:
        url = f"https://api.mfapi.in/mf/{code}"
        res = requests.get(url, timeout=10).json()
        all_data.append({"code": code, "name": res['meta']['scheme_name'], "nav": res['data'][0]['nav'], "date": res['data'][0]['date']})
        print("Ho gaya:", code)
    except Exception as e:
        print("Fail:", code, e)
df = pd.DataFrame(all_data)
df.to_csv("data/mutual_funds_day1.csv", index=False)
print("Ho gaya! File ban gayi")
print(df)