import streamlit as st
import plotly.express as px
from utils.data_loader import load_investor_data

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

df_exp = load_investor_data()

st.title("🤝 Investor Analysis")

investor = st.selectbox(
    "Select Investor",
    sorted(df_exp['Investors_clean'].unique())
)

investor_df = df_exp[df_exp['Investors_clean'] == investor]

st.metric("Total Funding (₹ Cr)", investor_df['AmountInCrore'].sum())
st.metric("Total Deals", investor_df.shape[0])

trend = (
    investor_df
    .groupby(investor_df['Date'].dt.year)['AmountInCrore']
    .sum()
    .reset_index()
)

fig = px.line(trend, x='Date', y='AmountInCrore', markers=True)
st.plotly_chart(fig, use_container_width=True)
