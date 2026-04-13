import streamlit as st
import plotly.express as px
from utils.data_loader import load_main_data

st.markdown("""
<style>
.main {
    background-color: #0E1117;
}
h1, h2, h3 {
    color: #FFFFFF;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
df = load_main_data()

st.title("📊 Startup Funding Dashboard")
st.caption("High-level overview of Indian startup funding ecosystem")

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.header("🔎 Dashboard Filters")

years = sorted(df['Year'].unique())
cities = sorted(df['CityLocation'].unique())
sectors = sorted(df['IndustryVertical'].unique())

selected_years = st.sidebar.multiselect("Year", years, default=years)
selected_cities = st.sidebar.multiselect("City", cities, default=cities)
selected_sectors = st.sidebar.multiselect("Sector", sectors, default=sectors)

filtered_df = df[
    (df['Year'].isin(selected_years)) &
    (df['CityLocation'].isin(selected_cities)) &
    (df['IndustryVertical'].isin(selected_sectors))
]

# ---------------- KPIs ----------------
st.markdown("## 📌 Key Performance Indicators")

col1, col2, col3 = st.columns(3)

col1.metric(
    "💰 Total Funding (₹ Cr)",
    f"{filtered_df['AmountInCrore'].sum():,.2f}"
)

col2.metric(
    "📊 Average Deal Size (₹ Cr)",
    f"{filtered_df['AmountInCrore'].mean():,.2f}"
)

col3.metric(
    "🤝 Total Deals",
    filtered_df.shape[0]
)

# ---------------- YEAR-WISE TREND ----------------
st.markdown("## 📈 Year-wise Funding Trend")

year_trend = (
    filtered_df
    .groupby("Year")["AmountInCrore"]
    .sum()
    .reset_index()
)

fig_trend = px.line(
    year_trend,
    x="Year",
    y="AmountInCrore",
    markers=True
)

st.plotly_chart(fig_trend, use_container_width=True)

# ---------------- TOP STARTUPS ----------------
st.markdown("## 🚀 Top Funded Startups")

top_startups = (
    filtered_df
    .groupby("StartupName")["AmountInCrore"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig_startups = px.bar(
    top_startups,
    x=top_startups.values,
    y=top_startups.index,
    orientation='h'
)

st.plotly_chart(fig_startups, use_container_width=True)

# ---------------- CITY ANALYSIS ----------------
st.markdown("## 🏙️ Top Cities by Funding")

top_cities = (
    filtered_df
    .groupby("CityLocation")["AmountInCrore"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(top_cities)

# ---------------- SECTOR ANALYSIS ----------------
st.markdown("## 🏭 Top Sectors by Funding")

top_sectors = (
    filtered_df
    .groupby("IndustryVertical")["AmountInCrore"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(top_sectors)
