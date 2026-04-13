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

df = load_main_data()

st.title("📈 Funding Trends Analysis")
st.caption("How Indian startup funding has evolved over time")

# ---------------- YEARLY FUNDING TREND ----------------
st.markdown("## 💰 Total Funding Trend")

yearly_funding = (
    df.groupby("Year")["AmountInCrore"]
    .sum()
    .reset_index()
)

fig1 = px.line(
    yearly_funding,
    x="Year",
    y="AmountInCrore",
    markers=True
)

st.plotly_chart(fig1, use_container_width=True)

st.info(
    "This chart shows how overall startup funding in India has evolved year by year."
)

# ---------------- DEAL COUNT TREND ----------------
st.markdown("## 🤝 Deal Count Trend")

deal_trend = (
    df.groupby("Year")
    .size()
    .reset_index(name="Deals")
)

fig2 = px.line(
    deal_trend,
    x="Year",
    y="Deals",
    markers=True
)

st.plotly_chart(fig2, use_container_width=True)

# ---------------- AVERAGE DEAL SIZE TREND ----------------
st.markdown("## 📊 Average Deal Size Trend")

avg_deal = (
    df.groupby("Year")["AmountInCrore"]
    .mean()
    .reset_index()
)

fig3 = px.line(
    avg_deal,
    x="Year",
    y="AmountInCrore",
    markers=True
)

st.plotly_chart(fig3, use_container_width=True)

# ---------------- SECTOR TRENDS ----------------
st.markdown("## 🏭 Sector Growth Trend")

sector = st.selectbox(
    "Select Sector",
    sorted(df['IndustryVertical'].unique())
)

sector_trend = (
    df[df['IndustryVertical'] == sector]
    .groupby("Year")["AmountInCrore"]
    .sum()
    .reset_index()
)

fig4 = px.line(
    sector_trend,
    x="Year",
    y="AmountInCrore",
    markers=True,
    title=f"Funding Trend for {sector.title()} Sector"
)

st.plotly_chart(fig4, use_container_width=True)

# ---------------- CITY TRENDS ----------------
st.markdown("## 🏙️ City Funding Trend")

city = st.selectbox(
    "Select City",
    sorted(df['CityLocation'].unique())
)

city_trend = (
    df[df['CityLocation'] == city]
    .groupby("Year")["AmountInCrore"]
    .sum()
    .reset_index()
)

fig5 = px.line(
    city_trend,
    x="Year",
    y="AmountInCrore",
    markers=True,
    title=f"Funding Trend for {city.title()}"
)

st.plotly_chart(fig5, use_container_width=True)
