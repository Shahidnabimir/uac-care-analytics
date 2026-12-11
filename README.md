UAC Care Transition & Placement Outcome Analytics (2023–2025)

An interactive longitudinal data analytics dashboard built with Python, Pandas, NumPy, Plotly, and Streamlit to evaluate custody pipeline velocity, shelter capacity load, and sponsor reunification efficiency across 720 reporting days (2023–2025).
Live Interactive Dashboard: [https://uac-care-analytics-hgdawcjczbfernkrbnglhk.streamlit.app/]

Executive Overview

Timely transition of Unaccompanied Alien Children (UAC) from Customs and Border Protection (CBP) apprehension into Department of Health and Human Services (HHS) shelter care—and ultimately to vetted sponsors—is critical for child welfare and operational capacity management. This project analyzes daily pipeline throughput, year-over-year volume shifts, and weekday vs. weekend operational bottlenecks.

Key Empirical Findings (720 Reporting Days)

• Overall Pipeline Volume: Tracked 67,337 total CBP apprehensions, 92,641 transfers to HHS custody, and 124,853 sponsor discharges, yielding an overall Throughput Ratio of 1.85 (net system drawdown over the multi-year window).
• Transfer vs. Discharge Velocity: Achieved a 69.10% Mean Transfer Efficiency (CBP to HHS) alongside a 2.37% Mean Discharge Effectiveness (daily sponsor placement rate relative to active HHS shelter load).
• Multi-Year Contraction & Stabilization (2023–2025):
	• 2023 (230 days): High operational volume averaging 117.63 daily inflows, 8,646.07 active HHS shelter load, and 288.02 daily discharges (83.00% transfer efficiency; 3.34% discharge effectiveness).
	• 2024 (251 days): Peak daily inflow average of 148.07 with 7,042.96 average HHS load and 205.93 daily discharges (78.34% transfer efficiency; 2.90% discharge effectiveness).
	• 2025 (239 days): Sharp reduction in daily inflows to 13.03 and active HHS shelter load down to 2,542.84, with 28.95 daily discharges (46.03% transfer efficiency; 0.90% discharge effectiveness).
• Weekday vs. Weekend Dynamics: Across 590 weekdays vs. 130 weekend reporting days, weekend operations actually recorded slightly higher transfer efficiency (70.01% vs. 68.90%), higher discharge effectiveness (2.84% vs. 2.27%), and a steeper net backlog drawdown (-117.90 vs. -71.51).

Project Architecture

Show Code
Download diagram SVG

Tech Stack

• Frontend & Deployment: Streamlit, Streamlit Community Cloud
• Data Manipulation & Math: Python 3.13, Pandas, NumPy
• Interactive Visualization: Plotly Express / Plotly Graph Objects

Run Locally

1. Clone the repository:bash
git clone https://github.com/Shahidnabimir/uac-care-analytics
cd uac-care-analytics
Use code with caution.


2. Create and activate a virtual environment:bash
python -m venv venv
# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# macOS/Linux:
source venv/bin/activate
Use code with caution.


3. Install dependencies:bash
pip install -r requirements.txt
Use code with caution.


4. Launch the Streamlit dashboard:bash
streamlit run app.py
Use code with caution.