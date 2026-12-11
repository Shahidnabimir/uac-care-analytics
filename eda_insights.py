from data_processor import load_and_process_data

df = load_and_process_data("uac_data.csv")
df['Year'] = df['Date'].dt.year

print("=== OVERALL PIPELINE SUMMARY (2023–2025) ===")
print(f"Reporting Days: {len(df)}")
print(f"Total Apprehensions: {df['Apprehensions'].sum():,.0f}")
print(f"Total Transfers to HHS: {df['Transfers_to_HHS'].sum():,.0f}")
print(f"Total Sponsor Discharges: {df['Discharges'].sum():,.0f}")
print(f"Throughput Ratio: {df['Discharges'].sum() / df['Apprehensions'].sum():.2f}")
print(f"Mean Transfer Efficiency: {df['Transfer_Efficiency'].mean()*100:.2f}%")
print(f"Mean Discharge Effectiveness: {df['Discharge_Effectiveness'].mean()*100:.2f}%")

print("\n=== YEAR-OVER-YEAR COMPARISON ===")
yearly = df.groupby('Year').agg(
    Days=('Date', 'count'),
    Avg_Inflow=('Apprehensions', 'mean'),
    Avg_HHS_Load=('HHS_Care', 'mean'),
    Avg_Discharges=('Discharges', 'mean'),
    Transfer_Eff_Pct=('Transfer_Efficiency', lambda x: x.mean()*100),
    Discharge_Eff_Pct=('Discharge_Effectiveness', lambda x: x.mean()*100)
)
print(yearly.round(2).to_string())

print("\n=== WEEKDAY VS. WEEKEND BOTTLENECK ===")
wknd = df.groupby('Day_Type').agg(
    Days=('Date', 'count'),
    Transfer_Eff_Pct=('Transfer_Efficiency', lambda x: x.mean()*100),
    Discharge_Eff_Pct=('Discharge_Effectiveness', lambda x: x.mean()*100),
    Avg_Net_Backlog=('Daily_Net_Backlog', 'mean')
)
print(wknd.round(2).to_string())
