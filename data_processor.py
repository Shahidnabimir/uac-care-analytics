import pandas as pd
import numpy as np
import streamlit as st

@st.cache_data
def load_and_process_data(filepath):
    df = pd.read_csv(filepath).dropna(how='all').copy()
    
    df.columns = [
        'Date', 'Apprehensions', 'CBP_Custody',
        'Transfers_to_HHS', 'HHS_Care', 'Discharges'
    ]
    
    df['Date'] = pd.to_datetime(df['Date'])
    numeric_cols = ['Apprehensions', 'CBP_Custody', 'Transfers_to_HHS', 'HHS_Care', 'Discharges']
    
    for col in numeric_cols:
        df[col] = df[col].astype(str).str.replace(',', '', regex=False).str.strip()
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
        
    df = df.sort_values('Date').reset_index(drop=True)
    
    # 1. Transfer Efficiency Ratio (CBP -> HHS)
    df['Transfer_Efficiency'] = np.where(df['CBP_Custody'] > 0, df['Transfers_to_HHS'] / df['CBP_Custody'], 0)
    
    # 2. Discharge Effectiveness Index (HHS -> Sponsor)
    df['Discharge_Effectiveness'] = np.where(df['HHS_Care'] > 0, df['Discharges'] / df['HHS_Care'], 0)
    
    # 3. Pipeline Throughput Rate (Exits / Entries)
    df['Pipeline_Throughput'] = np.where(df['Apprehensions'] > 0, df['Discharges'] / df['Apprehensions'], np.nan)
    
    # 4. Backlog Accumulation Rate
    df['Daily_Net_Backlog'] = df['Apprehensions'] - df['Discharges']
    df['Cumulative_Net_Flow'] = df['Daily_Net_Backlog'].cumsum()
    
    # 5. Rolling Averages & Outcome Stability Score
    df['Transfer_Eff_7d'] = df['Transfer_Efficiency'].rolling(7, min_periods=1).mean()
    df['Discharge_Eff_7d'] = df['Discharge_Effectiveness'].rolling(7, min_periods=1).mean()
    
    roll_mean = df['Discharge_Effectiveness'].rolling(14, min_periods=3).mean()
    roll_std = df['Discharge_Effectiveness'].rolling(14, min_periods=3).std()
    df['Outcome_Stability_Score'] = np.where(roll_mean > 0, 1 - (roll_std / roll_mean), 1).clip(0, 1)
    
    # Temporal Features
    df['Day_Type'] = np.where(df['Date'].dt.dayofweek >= 5, 'Weekend', 'Weekday')
    df['Year_Month'] = df['Date'].dt.to_period('M').astype(str)
    
    return df


