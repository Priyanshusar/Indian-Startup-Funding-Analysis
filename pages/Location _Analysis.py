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

st.title("📍 Location Analysis")

city = st.selectbox(
    "Select City",
    sorted(df['CityLocation'].unique())
)

city_df = df[df['CityLocation'] == city]

st.metric("Total Funding (₹ Cr)", city_df['AmountInCrore'].sum())
st.metric("Total Deals", city_df.shape[0])

top_startups = (
    city_df.groupby("StartupName")["AmountInCrore"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(top_startups)
