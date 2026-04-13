import streamlit as st
from utils.data_loader import load_main_data



# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Indian Startup Funding Analysis",
    page_icon="📊",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
df = load_main_data()

# ---------------- TITLE ----------------
st.title("Indian Startup Funding Analysis")
st.subheader("Interactive Analytics Platform for Startup Ecosystem")

st.markdown("""
Welcome to the **Indian Startup Funding Analysis Platform** 🚀  

This application helps you explore:
- 📊 Overall funding trends  
- 🏢 Startup-wise analysis  
- 🤝 Investor insights  
- 📍 City & sector performance  
- 📈 Growth trends over time  

👉 Use the **sidebar (left side)** to navigate between different analysis pages.
""")

# ---------------- QUICK OVERVIEW ----------------
st.markdown("## 📌 Quick Overview")

col1, col2, col3 = st.columns(3)

col1.metric("💰 Total Funding (₹ Cr)", round(df['AmountInCrore'].sum(), 2))
col2.metric("📊 Avg Funding (₹ Cr)", round(df['AmountInCrore'].mean(), 2))
col3.metric("🤝 Total Deals", df.shape[0])

# ---------------- TOP 5 STARTUPS ----------------
st.markdown("## 🚀 Top 5 Funded Startups")

top_startups = (
    df.groupby("StartupName")["AmountInCrore"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

st.bar_chart(top_startups)

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("Built using Streamlit • Data Analysis Project")