from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Customer Intelligence Platform",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

DATA_PATH = Path(__file__).parent / "customer_churn_dashboard_data.csv"

# ---------- NEON LIQUID GLASS THEME ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}
.stApp {
    background:
      radial-gradient(ellipse at 10% 0%, #102c50 0%, transparent 38%),
      radial-gradient(ellipse at 90% 10%, #102b45 0%, transparent 32%),
      linear-gradient(135deg, #07111f 0%, #091a2d 55%, #071321 100%);
    color: #eaf5ff;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0b1d32, #081525);
    border-right: 1px solid rgba(0,220,255,.18);
}
[data-testid="stHeader"] {
    background: rgba(7,17,31,.7);
}
h1, h2, h3 {
    color: #effaff !important;
}
p, label, span {
    color: #c4d7e8;
}
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(20,48,76,.85), rgba(9,26,45,.85));
    border: 1px solid rgba(0,220,255,.22);
    padding: 19px 20px;
    border-radius: 16px;
    box-shadow: 0 0 22px rgba(0,190,255,.07);
}
div[data-testid="stMetricLabel"] {
    color: #9bb8d0 !important;
}
div[data-testid="stMetricValue"] {
    color: #5ee7ff !important;
    font-weight: 800;
}
.glass {
    background: linear-gradient(145deg, rgba(21,52,82,.78), rgba(9,26,44,.78));
    border: 1px solid rgba(0,220,255,.20);
    border-radius: 18px;
    padding: 20px;
    box-shadow: 0 8px 32px rgba(0,0,0,.16), inset 0 1px rgba(255,255,255,.04);
}
.hero {
    background: linear-gradient(110deg, rgba(13,44,73,.95), rgba(10,28,49,.8));
    border: 1px solid rgba(0,220,255,.28);
    border-radius: 22px;
    padding: 27px 30px;
    margin-bottom: 22px;
    box-shadow: 0 0 35px rgba(0,190,255,.09);
}
.hero-title {
    font-size: 29px;
    font-weight: 800;
    color: #f0fbff;
    letter-spacing: -.8px;
}
.hero-sub {
    color: #91b7d2;
    font-size: 13px;
    margin-top: 6px;
}
.neon {
    color: #54eaff;
}
.section-title {
    color: #dff8ff;
    font-size: 18px;
    font-weight: 700;
    margin: 10px 0 14px;
}
div.stButton > button {
    background: linear-gradient(90deg, #087eae, #08c6dc);
    color: white;
    border: 0;
    border-radius: 10px;
    font-weight: 700;
}
div.stDownloadButton > button {
    background: linear-gradient(90deg, #087eae, #08c6dc);
    color: white;
    border: 0;
    border-radius: 10px;
    font-weight: 700;
}
[data-testid="stDataFrame"] {
    border: 1px solid rgba(0,220,255,.16);
    border-radius: 12px;
}
hr {
    border-color: rgba(0,220,255,.15);
}
</style>
""", unsafe_allow_html=True)

# ---------- DATA ----------
@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)

    required = [
        "customerID", "Churn_Probability",
        "Predicted_Churn", "Risk_Category",
        "Recommended_Action"
    ]
    missing = [c for c in required if c not in data.columns]
    if missing:
        raise ValueError(f"Missing columns in CSV: {missing}")

    data["Churn_Probability"] = pd.to_numeric(
        data["Churn_Probability"], errors="coerce"
    )
    data["Predicted_Churn"] = pd.to_numeric(
        data["Predicted_Churn"], errors="coerce"
    ).fillna(0).astype(int)

    data["Risk_Category"] = data["Risk_Category"].astype(str)
    data["customerID"] = data["customerID"].astype(str)

    return data

try:
    df = load_data()
except Exception as e:
    st.error(f"Unable to load dashboard data: {e}")
    st.stop()

# ---------- SIDEBAR ----------
st.sidebar.markdown("## ◈ CUSTOMER AI")
st.sidebar.caption("INTELLIGENCE CONTROL CENTER")
st.sidebar.markdown("---")

st.sidebar.markdown("### Risk Filters")
risk_options = ["Low Risk", "Medium Risk", "High Risk"]
selected_risks = st.sidebar.multiselect(
    "Select customer risk",
    risk_options,
    default=risk_options
)

search_id = st.sidebar.text_input(
    "Customer ID Search",
    placeholder="Enter customer ID..."
)

st.sidebar.markdown("---")
st.sidebar.markdown("### Platform Information")
st.sidebar.caption(f"Customers loaded: {len(df):,}")
st.sidebar.caption("Model: XGBoost")
st.sidebar.caption("Scoring: Churn probability")
st.sidebar.caption("Environment: Portfolio demonstration")

# ---------- FILTERS ----------
filtered = df[df["Risk_Category"].isin(selected_risks)].copy()

if search_id.strip():
    search_value = search_id.strip()

    if search_value.isdigit():
        filtered = filtered[
            filtered["customerID"].str.match(
                "^" + search_value + r"-",
                na=False
            )
        ]
    else:
        filtered = filtered[
            filtered["customerID"].str.contains(
                search_value,
                case=False,
                na=False,
                regex=False
            )
        ]

# ---------- HEADER ----------
st.markdown("""
<div class="hero">
  <div class="hero-title">◈ Customer Intelligence <span class="neon">Platform</span></div>
  <div class="hero-sub">
    AI-POWERED CHURN PREDICTION · CUSTOMER RISK ANALYTICS · RETENTION INTELLIGENCE
  </div>
</div>
""", unsafe_allow_html=True)

st.caption("Executive overview | Customer risk monitoring and retention decision support")

# ---------- KPI METRICS ----------
total_customers = len(filtered)
high_risk = (filtered["Risk_Category"] == "High Risk").sum()
medium_risk = (filtered["Risk_Category"] == "Medium Risk").sum()
low_risk = (filtered["Risk_Category"] == "Low Risk").sum()

avg_risk = (
    filtered["Churn_Probability"].mean() * 100
    if total_customers else 0
)
predicted_churn = filtered["Predicted_Churn"].sum()

k1, k2, k3, k4 = st.columns(4)
k1.metric("Customers", f"{total_customers:,}")
k2.metric("High Risk", f"{high_risk:,}")
k3.metric("Predicted Churn", f"{predicted_churn:,}")
k4.metric("Average Risk", f"{avg_risk:.1f}%")

st.markdown("---")

# ---------- CHARTS ----------
left, right = st.columns(2)

with left:
    st.markdown('<div class="section-title">◉ Customer Risk Distribution</div>',
                unsafe_allow_html=True)

    risk_counts = (
        filtered["Risk_Category"]
        .value_counts()
        .reindex(risk_options, fill_value=0)
        .reset_index()
    )
    risk_counts.columns = ["Risk Category", "Customers"]

    fig = px.pie(
        risk_counts,
        names="Risk Category",
        values="Customers",
        hole=.68,
        color="Risk Category",
        color_discrete_map={
            "Low Risk": "#20d9a0",
            "Medium Risk": "#ffbf5f",
            "High Risk": "#ff557d"
        }
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#d9efff",
        legend_title_text="",
        margin=dict(t=15, b=15, l=10, r=10)
    )
    fig.update_traces(
        textposition="inside",
        textinfo="percent+label",
        marker=dict(line=dict(color="#0a1a2c", width=3))
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.markdown('<div class="section-title">◉ Average Churn Probability</div>',
                unsafe_allow_html=True)

    avg_by_risk = (
        filtered.groupby("Risk_Category", observed=False)
        ["Churn_Probability"].mean()
        .reindex(risk_options)
        .dropna()
        .reset_index()
    )
    avg_by_risk["Average Risk %"] = (
        avg_by_risk["Churn_Probability"] * 100
    )

    fig2 = px.bar(
        avg_by_risk,
        x="Risk_Category",
        y="Average Risk %",
        color="Risk_Category",
        color_discrete_map={
            "Low Risk": "#20d9a0",
            "Medium Risk": "#ffbf5f",
            "High Risk": "#ff557d"
        },
        text_auto=".1f"
    )
    fig2.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#d9efff",
        showlegend=False,
        xaxis_title="Risk Category",
        yaxis_title="Average Probability (%)",
        margin=dict(t=20, b=15, l=10, r=10)
    )
    fig2.update_xaxes(gridcolor="rgba(150,200,230,.10)")
    fig2.update_yaxes(gridcolor="rgba(150,200,230,.10)")
    st.plotly_chart(fig2, use_container_width=True)

# ---------- BUSINESS INSIGHTS ----------
st.markdown("---")
st.markdown("### ◈ Retention Action Center")

if high_risk > 0:
    st.warning(
        f"{high_risk:,} customers are classified as High Risk. "
        "Prioritize human-reviewed retention outreach."
    )
if medium_risk > 0:
    st.info(
        f"{medium_risk:,} customers are Medium Risk. "
        "Consider proactive engagement and service reviews."
    )
if low_risk > 0:
    st.success(
        f"{low_risk:,} customers are Low Risk. "
        "Continue regular engagement and monitor changes."
    )

# ---------- CUSTOMER TABLE ----------
st.markdown("---")
st.markdown("### ◈ Customer Explorer")
st.caption("Search, filter and review customer-level churn predictions.")

display_columns = [
    "customerID", "Risk_Category", "Churn_Probability",
    "Predicted_Churn", "Recommended_Action"
]
display_columns += [
    c for c in ["tenure", "Contract", "MonthlyCharges"]
    if c in filtered.columns
]
display_columns = [c for c in display_columns if c in filtered.columns]

table_df = filtered[display_columns].copy()
if "Churn_Probability" in table_df.columns:
    table_df["Churn_Probability"] = (
        table_df["Churn_Probability"] * 100
    ).round(2)

st.dataframe(
    table_df,
    use_container_width=True,
    hide_index=True,
    height=340
)

# ---------- CUSTOMER PROFILE ----------
st.markdown("---")
st.markdown("### ◈ Individual Customer Intelligence")

if not filtered.empty:
    selected_customer = st.selectbox(
        "Select Customer ID",
        filtered["customerID"].tolist()
    )

    customer = filtered[
        filtered["customerID"] == selected_customer
    ].iloc[0]

    p1, p2, p3 = st.columns(3)
    probability = float(customer["Churn_Probability"]) * 100

    p1.metric("Churn Probability", f"{probability:.2f}%")
    p2.metric("Risk Category", customer["Risk_Category"])
    p3.metric(
        "Predicted Churn",
        "Yes" if customer["Predicted_Churn"] == 1 else "No"
    )

    st.markdown(
        f'<div class="glass"><b>Recommended Action</b><br><br>'
        f'<span class="neon">{customer["Recommended_Action"]}</span></div>',
        unsafe_allow_html=True
    )

    detail_columns = [
        c for c in [
            "tenure", "Contract", "MonthlyCharges", "TotalCharges",
            "InternetService", "PaymentMethod", "TotalServices"
        ] if c in customer.index
    ]

    if detail_columns:
        st.markdown("#### Customer Details")
        details = pd.DataFrame({
            "Attribute": detail_columns,
            "Value": [str(customer[c]) for c in detail_columns]
        })
        st.dataframe(details, hide_index=True, use_container_width=True)
else:
    st.info("No customers match the selected filters.")

# ---------- EXPORT ----------
st.markdown("---")
st.markdown("### ◈ Export Center")

csv_data = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Filtered Customer Report",
    data=csv_data,
    file_name="customer_churn_filtered_report.csv",
    mime="text/csv",
    use_container_width=True
)

st.caption(
    "Portfolio demonstration: predictions for the full historical dataset "
    "include training observations. Do not interpret them as independent "
    "out-of-sample performance or guaranteed future churn."
)
