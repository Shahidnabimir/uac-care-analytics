
Care Transition Efficiency & Placement Outcome Analytics (2023–2025)


An end-to-end process analytics pipeline and interactive decision-support dashboard evaluating transition velocity, bottleneck accumulation, and sponsor placement stability across the U.S. Unaccompanied Alien Children (UAC) custody workflow (CBP Custody → HHS Care → Sponsor Reunification).

Project Links & Deliverables

• Live Interactive Dashboard: Launch Streamlit Application

• Published Research Paper (Open Access): View on Zenodo | https://zenodo.org/records/25095573

• Author: Shahid Nabi Mir | Data Analytics Intern, Unified Mentor


Key Analytical Findings (720 Reporting Days)

• Net Multi-Year Clearance: Across 720 reporting days (2023–2025), 124,853 sponsor discharges outpaced 67,337 CBP apprehensions, yielding a cumulative Throughput Ratio of 1.85x (-57,516 net backlog reduction).
• Primary Structural Bottleneck: Front-end CBP-to-HHS transfers averaged 69.10% Transfer Efficiency, whereas back-end sponsor placement averaged 2.37% Discharge Effectiveness, identifying sponsor vetting and discharge logistics as the core pacing constraint.
• 2025 Low-Inflow Stagnation: Daily apprehensions contracted by over 90% from 2024 (148.07) to 2025 (13.03), yet Discharge Effectiveness also dropped from 2.90% to 0.90%, highlighting persistent complex cases in residual shelter loads.
• Weekend Operational Resilience: Weekend reporting cycles outperformed weekdays across transfer efficiency (70.01% vs. 68.90%), discharge effectiveness (2.84% vs. 2.27%), and net daily backlog drawdown (-117.90 vs. -71.51).

Core Process KPIs

• Transfer Efficiency Ratio: Transfers to HHS ÷ Active CBP Custody
• Discharge Effectiveness Index: Discharges ÷ Active HHS Care
• Pipeline Throughput Rate: Total Discharges ÷ Total Apprehensions
• Backlog Accumulation Rate: Apprehensions − Discharges
• Outcome Stability Score: 1 − (14-Day Rolling Std Dev ÷ 14-Day Rolling Mean of Discharge Effectiveness)
<img width="951" height="532" alt="Screenshot 2026-12-11 202715" src="https://github.com/user-attachments/assets/826eb9d3-7ae2-474a-81d3-5af3b97afca5" />


Repository Structure

## Repository Structure

```text
uac-care-analytics/
├── app.py                # Main Streamlit dashboard UI & threshold alert engine
├── data_processor.py     # Data cleaning, feature engineering & KPI computations
├── charts.py             # Interactive Plotly visualizations (Sankey, trends, backlog)
├── eda_insights.py       # Statistical summary script for longitudinal & regime analysis
├── uac_data.csv          # Operational flow dataset (2023–2025)
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
```


## Run Locally
git clone https://github.com/<YOUR-USERNAME>/uac-care-analytics.git
cd uac-care-analytics
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py























