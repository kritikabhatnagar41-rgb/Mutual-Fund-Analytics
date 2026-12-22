from pathlib import Path
BASE = Path("bluestock_mf_capstone")
(BASE/"reports").mkdir(exist_ok=True)

# 1. README.md
(BASE/"README.md").write_text("""# Bluestock Mutual Fund Capstone
Mutual Fund data ka EDA, Risk Analysis aur Dashboard - Python, SQL, Power BI se.

## Key Findings
- SBI sabse bada AMC - 12.5 Lakh Cr AUM
- SIP Dec 2025 me all-time high - 31,002 Cr
- Folio Count double - 13.26 Cr se 26.12 Cr
- Sharpe sabse achha - ICICI Bluechip

## Folder Structure
data/raw, data/processed, sql/, dashboard/, reports/

## Tools Used
MS Excel, Power BI, Python, SQLite
""")
print("README ban gaya!")

# 2. PPT - 5 Slides
try:
    from pptx import Presentation
    from pptx.util import Inches, Pt
    prs = Presentation()
    prs.slide_width = Inches(13.33); prs.slide_height = Inches(7.5)
    slides_data = [
        ("Bluestock Mutual Fund Analysis", "Kritika Bhatnagar | B.Tech ECE | EDA + Risk + Dashboard"),
        ("Industry Overview", "Total AUM: 81 Lakh Cr\nSIP Dec 2025: 31,002 Cr (All-time High)\nFolios: 26.12 Cr | Schemes: 1,908"),
        ("Fund Performance", "SBI sabse bada AMC - 12.5 Lakh Cr\nICICI ka Sharpe sabse achha\nSmall Cap me return jyada, risk bhi jyada"),
        ("Investor Analytics", "18-30 age group sabse jyada invest karta hai\nMaharashtra Top State hai\nT30 me 68% SIP aata hai"),
        ("Recommendation", "Low Risk -> Large Cap Funds\nModerate Risk -> Flexi Cap Funds\nHigh Risk -> Small Cap Funds\nThank You!"),
    ]
    for title, body in slides_data:
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        slide.shapes.title.text = title
        slide.placeholders[1].text = body
        for p in slide.placeholders[1].text_frame.paragraphs:
            for r in p.runs: r.font.size = Pt(20)
    prs.save(BASE/"reports/Presentation.pptx")
    print("PPT ban gaya! 5 slides")
except Exception as e:
    print("PPT ke liye pip install karna hoga:", e)

# 3. Final Report - Text file
(BASE/"reports/Final_Report.txt").write_text("""Bluestock Mutual Fund - Final Report
1. Objective: Mutual Fund data ka EDA aur Risk Analysis
2. EDA Findings: AUM double, SIP all-time high, Folio double
3. Risk: VaR, CVaR, Sharpe se Small Cap sabse risky
4. Dashboard: 4 Page Power BI Dashboard banaya
5. Recommendation: Risk ke hisab se Top 3 Funds suggest kiye
""")
print("Report ban gaya! D7 COMPLETE!")