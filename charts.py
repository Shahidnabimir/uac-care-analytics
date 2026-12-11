import plotly.express as px
import plotly.graph_objects as go

def plot_sankey_flow(df):
    fig = go.Figure(data=[go.Sankey(
        node=dict(
            pad=20, thickness=20,
            label=["CBP Apprehensions", "HHS Shelter Care", "Sponsor Reunification"],
            color=["#EF553B", "#636EFA", "#00CC96"]
        ),
        link=dict(
            source=[0, 1], target=[1, 2],
            value=[df['Transfers_to_HHS'].sum(), df['Discharges'].sum()],
            color=["rgba(99, 110, 250, 0.3)", "rgba(0, 204, 150, 0.3)"]
        )
    )])
    fig.update_layout(title="Cumulative Stage Transitions", height=340, margin=dict(l=10, r=10, t=40, b=10))
    return fig

def plot_active_load(df):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['Date'], y=df['HHS_Care'], name="HHS Care Load", line=dict(color="#636EFA", width=2)))
    fig.add_trace(go.Scatter(x=df['Date'], y=df['CBP_Custody'], name="CBP Custody Load", yaxis="y2", line=dict(color="#EF553B", width=2)))
    fig.update_layout(
        title="Active System Load: HHS Care vs. CBP Custody", height=340,
        yaxis=dict(title="HHS Care"), yaxis2=dict(title="CBP Custody", overlaying="y", side="right"),
        legend=dict(orientation="h", y=1.12), margin=dict(l=10, r=10, t=40, b=10)
    )
    return fig

def plot_efficiency_trends(df, metric_mode, transfer_thresh):
    if metric_mode == "Efficiency Ratios (%)":
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=df['Date'], y=df['Transfer_Eff_7d']*100, name="Transfer Eff (7d %)", line=dict(color="#EF553B")))
        fig.add_hline(y=transfer_thresh*100, line_dash="dash", line_color="#EF553B", annotation_text="Transfer Threshold")
        fig.add_trace(go.Scatter(x=df['Date'], y=df['Discharge_Eff_7d']*100, name="Discharge Eff (7d %)", yaxis="y2", line=dict(color="#00CC96")))
        fig.update_layout(
            title="7-Day Rolling Transition Efficiency", height=360,
            yaxis=dict(title="Transfer Eff (%)"), yaxis2=dict(title="Discharge Eff (%)", overlaying="y", side="right"),
            legend=dict(orientation="h", y=1.12)
        )
    else:
        fig = go.Figure()
        fig.add_trace(go.Bar(x=df['Date'], y=df['Apprehensions'], name="Apprehensions", marker_color="#EF553B"))
        fig.add_trace(go.Bar(x=df['Date'], y=df['Transfers_to_HHS'], name="Transfers", marker_color="#636EFA"))
        fig.add_trace(go.Bar(x=df['Date'], y=df['Discharges'], name="Discharges", marker_color="#00CC96"))
        fig.update_layout(title="Daily Raw Flow Volumes", barmode="group", height=360, legend=dict(orientation="h", y=1.12))
    return fig

def plot_weekend_comparison(df):
    summary = df.groupby('Day_Type')[['Transfer_Efficiency', 'Discharge_Effectiveness']].mean().reset_index()
    summary['Transfer Efficiency (%)'] = summary['Transfer_Efficiency'] * 100
    summary['Discharge Effectiveness (%)'] = summary['Discharge_Effectiveness'] * 100
    fig = px.bar(
        summary, x='Day_Type', y=['Transfer Efficiency (%)', 'Discharge Effectiveness (%)'],
        barmode='group', title="Weekday vs. Weekend Speed", color_discrete_sequence=["#EF553B", "#00CC96"]
    )
    fig.update_layout(height=360, xaxis_title="", yaxis_title="Avg Rate (%)", legend=dict(orientation="h", y=1.12))
    return fig

def plot_backlog_and_stability(df):
    fig_back = px.area(df, x='Date', y='Daily_Net_Backlog', title="Daily Net Backlog (Apprehensions - Discharges)", color_discrete_sequence=["#AB63FA"])
    fig_back.add_hline(y=0, line_color="gray")
    fig_back.update_layout(height=350, yaxis_title="Net Daily Cases")

    monthly = df.groupby('Year_Month').agg(
        Avg_Discharge=('Discharge_Effectiveness', lambda x: x.mean()*100),
        Stability=('Outcome_Stability_Score', lambda x: x.mean()*100)
    ).reset_index()

    fig_stab = go.Figure()
    fig_stab.add_trace(go.Bar(x=monthly['Year_Month'], y=monthly['Avg_Discharge'], name="Avg Discharge Rate (%)", marker_color="#00CC96"))
    fig_stab.add_trace(go.Scatter(x=monthly['Year_Month'], y=monthly['Stability'], name="Stability Score (%)", yaxis="y2", line=dict(color="#FFA15A", width=3)))
    fig_stab.update_layout(
        title="Month-over-Month Discharge & Stability", height=350,
        yaxis=dict(title="Discharge Rate (%)"), yaxis2=dict(title="Stability (%)", overlaying="y", side="right", range=[0, 105]),
        legend=dict(orientation="h", y=1.15)
    )
    return fig_back, fig_stab
