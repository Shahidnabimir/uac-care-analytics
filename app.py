import streamlit as st
from data_processor import load_and_process_data
from charts import (
    plot_sankey_flow, plot_active_load, plot_efficiency_trends,
    plot_weekend_comparison, plot_backlog_and_stability
)

st.set_page_config(page_title="UAC Care Transition Analytics", page_icon="📊", layout="wide")

# Load Dataset
try:
    df = load_and_process_data("uac_data.csv")
except FileNotFoundError:
    uploaded = st.sidebar.file_uploader("Upload UAC CSV Dataset", type=["csv"])
    if uploaded:
        df = load_and_process_data(uploaded)
    else:
        st.warning("Place `uac_data.csv` in this folder or upload it in the sidebar.")
        st.stop()

# Sidebar Controls
st.sidebar.header("🎛️ Pipeline Controls")
min_d, max_d = df['Date'].min().date(), df['Date'].max().date()
date_range = st.sidebar.date_input("Date Range", value=(min_d, max_d), min_value=min_d, max_value=max_d)

if len(date_range) == 2:
    filtered_df = df[(df['Date'].dt.date >= date_range[0]) & (df['Date'].dt.date <= date_range[1])].copy()
else:
    filtered_df = df.copy()

metric_mode = st.sidebar.radio("Display Mode", ["Efficiency Ratios (%)", "Raw Volume Counts"])
st.sidebar.markdown("---")
st.sidebar.subheader("🚨 Threshold Alerts")
transfer_thresh = st.sidebar.slider("Min Transfer Efficiency (%)", 10, 100, 40) / 100.0
discharge_thresh = st.sidebar.slider("Min Discharge Effectiveness (%)", 0.5, 5.0, 1.5, step=0.1) / 100.0

# Header & Top KPIs
st.title("🏥 UAC Care Transition Efficiency & Placement Outcome Analytics")
st.markdown("Tracking flow velocity across **CBP Custody → HHS Care → Sponsor Placement**.")

inflow, exits = filtered_df['Apprehensions'].sum(), filtered_df['Discharges'].sum()
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Transfer Efficiency", f"{filtered_df['Transfer_Efficiency'].mean()*100:.1f}%")
c2.metric("Discharge Effectiveness", f"{filtered_df['Discharge_Effectiveness'].mean()*100:.2f}%")
c3.metric("Pipeline Throughput", f"{(exits/inflow if inflow > 0 else 0):.2f}x")
c4.metric("Net Backlog Change", f"{int(inflow - exits):+,}", delta_color="inverse")
c5.metric("Outcome Stability", f"{filtered_df['Outcome_Stability_Score'].mean()*100:.1f}%")

# Visual Threshold Alert
low_t = (filtered_df['Transfer_Efficiency'] < transfer_thresh).sum()
low_d = (filtered_df['Discharge_Effectiveness'] < discharge_thresh).sum()
if low_t > 0 or low_d > 0:
    st.warning(f"⚠️ **Alerts Triggered:** {low_t} days below Transfer threshold & {low_d} days below Discharge threshold.")

st.markdown("---")

# Module 1: Pipeline Flow
st.subheader("1. Care Pipeline Flow Visualization")
col1, col2 = st.columns([1.2, 1.8])
col1.plotly_chart(plot_sankey_flow(filtered_df), use_container_width=True)
col2.plotly_chart(plot_active_load(filtered_df), use_container_width=True)

# Module 2: Transition Efficiency
st.subheader("2. Transfer & Discharge Efficiency Panels")
col3, col4 = st.columns([2, 1])
col3.plotly_chart(plot_efficiency_trends(filtered_df, metric_mode, transfer_thresh), use_container_width=True)
col4.plotly_chart(plot_weekend_comparison(filtered_df), use_container_width=True)

# Module 3 & 4: Bottlenecks & Stability
st.subheader("3. Bottleneck Detection & Outcome Trend Analysis")
fig_back, fig_stab = plot_backlog_and_stability(filtered_df)
col5, col6 = st.columns(2)
col5.plotly_chart(fig_back, use_container_width=True)
col6.plotly_chart(fig_stab, use_container_width=True)

with st.expander("📄 View Derived KPI Dataset"):
    st.dataframe(filtered_df.sort_values('Date', ascending=False), use_container_width=True)
