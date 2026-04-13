import streamlit as st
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

st.title("🏢 Startup Analysis")

startup = st.selectbox(
    "Select Startup",
    sorted(df['StartupName'].unique())
)

startup_df = df[df['StartupName'] == startup]

st.metric("Total Funding (₹ Cr)", startup_df['AmountInCrore'].sum())
st.metric("Total Deals", startup_df.shape[0])

st.dataframe(startup_df)
