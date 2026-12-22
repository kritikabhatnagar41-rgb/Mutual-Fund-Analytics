from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
BASE = Path("bluestock_mf_capstone")
(BASE/"reports").mkdir(exist_ok=True)

# 1. 12 SLIDES PPT
prs = Presentation(); prs.slide_width=Inches(13.33); prs.slide_height=Inches(7.5)
data = [
 ("Bluestock Mutual Fund Analysis","Kritika Bhatnagar | B.Tech ECE | Capstone Project"),
 ("Problem & Objective","Investor ko sahi fund chunne me dikkat hoti hai. Objective: EDA + Risk se Top Funds nikalna"),
 ("Data Sources","AMFI, MFAPI, RBI - 7305 Cleaned Rows, 1908 Schemes"),
 ("Architecture","Excel -> Python ETL -> SQLite -> Power BI Dashboard"),
 ("EDA Highlights 1","AUM 81 Lakh Cr, SIP 31,002 Cr All-time High"),
 ("EDA Highlights 2","Folio 13.26 Cr se 26.12 Cr Double, T30 me 68% SIP"),
 ("Performance 1","SBI Top AMC 12.5 Lakh Cr, ICICI Sharpe Best"),
 ("Performance 2","VaR / CVaR: Small Cap sabse risky, Large Cap safe"),
 ("Dashboard 1","Page 1-2: Industry + Fund Performance"),
 ("Dashboard 2","Page 3-4: Investor + Comparison"),
 ("Key Findings","SIP badh raha hai, Young investor 18-30 top, Small Cap high risk-high return"),
 ("Thank You!","Recommendation: Low Risk-Large Cap, High Risk-Small Cap. Thank You!"),
]
for t,b in data:
    s=prs.slides.add_slide(prs.slide_layouts[1]); s.shapes.title.text=t; s.placeholders[1].text=b
prs.save(BASE/"reports/Bluestock_MF_Presentation.pptx")
print("12 slides PPT ban gaya!")

# 2. run_pipeline.py - Master file
(BASE/"run_pipeline.py").write_text('"""Master script - sab kuch ek saath chalata hai"""\nimport subprocess, sys\nfor f in ["etl.py","eda.py","performance.py"]:\n    print(f"Running {f}...")\n    subprocess.run([sys.executable, f])\nprint("Pipeline Complete!")\n')
print("run_pipeline ban gaya!")

# 3. Full README
(BASE/"README.md").write_text("""# Bluestock MF Capstone\n## Setup\npip install pandas python-pptx\n## How to Run ETL\npy run_pipeline.py\n## How to Open Dashboard\nPower BI me .pbix file kholo\n## Datasets\nAMFI SIP, Folio, AUM data - 7305 rows\n""")
print("Full README ban gaya!")
print("Ab PDF bacha hai - Google Slides se Download > PDF kar lo, wahi Final_Report.pdf ban jayega!")
