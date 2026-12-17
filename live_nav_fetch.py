import requests, pandas as pd, os

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "Data")
os.makedirs(OUT, exist_ok=True)

schemes = {
    125497: "HDFC_Top_100_Direct",
    119551: "SBI_Bluechip",
    120503: "ICICI_Bluechip",
    118632: "Nippon_Large_Cap",
    119092: "Axis_Bluechip",
    120841: "Kotak_Bluechip"
}

for code, name in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"
    print("Fetching", name, code)
    r = requests.get(url, timeout=20)
    data = r.json()
    nav_data = data.get("data", [])
    df = pd.DataFrame(nav_data)
    df.to_csv(os.path.join(OUT, f"live_nav_{name}_{code}.csv"), index=False)
    print(name, "saved:", df.shape, "Latest NAV:", df.iloc[0].to_dict() if len(df)>0 else "No data")

print("All live NAV fetched!")