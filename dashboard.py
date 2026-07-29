import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ---------------------------------------------
# Page setup
# ---------------------------------------------
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------
# Custom theme / styling
# ---------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500&family=JetBrains+Mono:wght@400;600&display=swap');

    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
    }

    /* Header block */
    .hero {
        padding: 1.6rem 2rem;
        border-radius: 14px;
        background: linear-gradient(135deg, #121B2E 0%, #0B1220 100%);
        border: 1px solid #23304A;
        margin-bottom: 1.5rem;
    }
    .hero h1 {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        font-size: 2.1rem;
        color: #EDEFF3;
        margin-bottom: 0.3rem;
        letter-spacing: -0.02em;
    }
    .hero p {
        color: #8B93A7;
        font-size: 0.95rem;
        margin-bottom: 0.9rem;
    }
    .accent-line {
        height: 3px;
        width: 100%;
        border-radius: 3px;
        background: linear-gradient(90deg, #E3B23C, #3FA796, #E3B23C);
        background-size: 200% 100%;
        animation: shimmer 6s ease-in-out infinite;
    }
    @keyframes shimmer {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* KPI cards */
    .kpi-card {
        background: #121B2E;
        border: 1px solid #23304A;
        border-radius: 12px;
        padding: 1.1rem 1.3rem;
        transition: transform 0.18s ease, border-color 0.18s ease;
    }
    .kpi-card:hover {
        transform: translateY(-3px);
        border-color: #E3B23C;
    }
    .kpi-label {
        color: #8B93A7;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 0.3rem;
    }
    .kpi-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.6rem;
        font-weight: 600;
        color: #EDEFF3;
    }
    .kpi-gold { color: #E3B23C; }
    .kpi-teal { color: #3FA796; }

    /* Section headers */
    .section-title {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        font-size: 1.15rem;
        color: #EDEFF3;
        margin: 0.4rem 0 0.8rem 0;
        border-left: 3px solid #E3B23C;
        padding-left: 0.6rem;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #0E1626;
        border-right: 1px solid #23304A;
    }

    /* Dataframe font */
    [data-testid="stDataFrame"] * {
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.85rem !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------
# Header
# ---------------------------------------------
st.markdown(
    """
    <div class="hero">
        <h1>📈 Sales Performance Dashboard</h1>
        <p>Live view of sales, quantity, and profit across categories and regions — filter the sidebar to explore.</p>
        <div class="accent-line"></div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------
# Load data
# ---------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("sales_data.csv")
    df["date"] = pd.to_datetime(df["date"])
    return df

df = load_data()

# ---------------------------------------------
# Sidebar filters
# ---------------------------------------------
st.sidebar.markdown("### 🎛️ Filters")

categories = sorted(df["category"].unique())
selected_categories = st.sidebar.multiselect(
    "Category", options=categories, default=categories
)

regions = sorted(df["region"].unique())
selected_region = st.sidebar.selectbox("Region", options=["All"] + regions)

min_sales, max_sales = float(df["sales"].min()), float(df["sales"].max())
sales_range = st.sidebar.slider(
    "Sales Range ($)", min_value=min_sales, max_value=max_sales,
    value=(min_sales, max_sales),
)

min_date, max_date = df["date"].min(), df["date"].max()
date_range = st.sidebar.date_input(
    "Date Range", value=(min_date, max_date), min_value=min_date, max_value=max_date
)

st.sidebar.markdown("---")
sort_option = st.sidebar.radio(
    "Sort table by", options=["Date", "Sales (High → Low)", "Profit (High → Low)"]
)

# ---------------------------------------------
# Apply filters
# ---------------------------------------------
filtered_df = df[df["category"].isin(selected_categories)]

if selected_region != "All":
    filtered_df = filtered_df[filtered_df["region"] == selected_region]

filtered_df = filtered_df[
    (filtered_df["sales"] >= sales_range[0]) & (filtered_df["sales"] <= sales_range[1])
]

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
    filtered_df = filtered_df[
        (filtered_df["date"] >= start_date) & (filtered_df["date"] <= end_date)
    ]

if sort_option == "Sales (High → Low)":
    filtered_df = filtered_df.sort_values("sales", ascending=False)
elif sort_option == "Profit (High → Low)":
    filtered_df = filtered_df.sort_values("profit", ascending=False)
else:
    filtered_df = filtered_df.sort_values("date")

# ---------------------------------------------
# KPI cards
# ---------------------------------------------
if len(filtered_df) > 0:
    avg_order = filtered_df["sales"].mean()
else:
    avg_order = 0

k1, k2, k3, k4 = st.columns(4)
kpi_data = [
    (k1, "Total Sales", f"${filtered_df['sales'].sum():,.0f}", "kpi-gold"),
    (k2, "Total Profit", f"${filtered_df['profit'].sum():,.0f}", "kpi-teal"),
    (k3, "Avg. Order Value", f"${avg_order:,.2f}", ""),
    (k4, "Records", f"{len(filtered_df):,}", ""),
]
for col, label, value, css_class in kpi_data:
    col.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value {css_class}">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.write("")

# ---------------------------------------------
# Tabs for organized views
# ---------------------------------------------
tab1, tab2, tab3 = st.tabs(["📊 Overview", "📈 Trends", "🧾 Raw Data"])

PLOTLY_TEMPLATE = "plotly_dark"
GOLD, TEAL = "#E3B23C", "#3FA796"

with tab1:
    st.markdown('<div class="section-title">Sales by Category</div>', unsafe_allow_html=True)
    cat_summary = (
        filtered_df.groupby("category")["sales"].sum().sort_values(ascending=False).reset_index()
    )
    fig_bar = px.bar(
        cat_summary, x="category", y="sales", template=PLOTLY_TEMPLATE,
        color="sales", color_continuous_scale=[TEAL, GOLD],
    )
    fig_bar.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        coloraxis_showscale=False, margin=dict(t=10, b=10),
    )
    st.plotly_chart(fig_bar, use_container_width=True)

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown('<div class="section-title">Sales Share by Region</div>', unsafe_allow_html=True)
        region_summary = filtered_df.groupby("region")["sales"].sum().reset_index()
        fig_pie = px.pie(
            region_summary, names="region", values="sales", template=PLOTLY_TEMPLATE,
            hole=0.55, color_discrete_sequence=[GOLD, TEAL, "#6C7A94", "#8B5FBF"],
        )
        fig_pie.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", margin=dict(t=10, b=10),
            legend=dict(orientation="h", y=-0.1),
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    with col_b:
        st.markdown('<div class="section-title">Top 5 Transactions</div>', unsafe_allow_html=True)
        top5 = filtered_df.sort_values("sales", ascending=False).head(5)[
            ["date", "category", "region", "sales", "profit"]
        ]
        st.dataframe(top5, use_container_width=True, hide_index=True)

with tab2:
    st.markdown('<div class="section-title">Sales Trend Over Time</div>', unsafe_allow_html=True)
    trend = filtered_df.groupby("date")["sales"].sum().reset_index()
    fig_line = px.area(
        trend, x="date", y="sales", template=PLOTLY_TEMPLATE,
    )
    fig_line.update_traces(line_color=GOLD, fillcolor="rgba(227,178,60,0.15)")
    fig_line.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", margin=dict(t=10, b=10))
    st.plotly_chart(fig_line, use_container_width=True)

    st.markdown('<div class="section-title">Sales vs. Profit Margin</div>', unsafe_allow_html=True)
    fig_scatter = px.scatter(
        filtered_df, x="sales", y="profit_margin", color="region",
        size="quantity", hover_data=["category", "date"],
        template=PLOTLY_TEMPLATE,
        color_discrete_sequence=[GOLD, TEAL, "#6C7A94", "#8B5FBF"],
    )
    fig_scatter.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", margin=dict(t=10, b=10),
        transition_duration=400,
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

with tab3:
    st.markdown('<div class="section-title">Filtered Raw Data</div>', unsafe_allow_html=True)
    st.dataframe(filtered_df, use_container_width=True, height=420)

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download filtered data as CSV",
        data=csv_data,
        file_name="filtered_sales_data.csv",
        mime="text/csv",
    )
    st.caption(f"Showing {len(filtered_df):,} of {len(df):,} total records.")
