import pandas as pd
import streamlit as st

@st.cache_data
def load_main_data():
    df = pd.read_csv("data/startup_funding_cleansed.csv")

    # Convert Date → datetime
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

    # Create Year column
    df['Year'] = df['Date'].dt.year

    # ✅ CLEAN STRING COLUMNS (CRITICAL)
    text_cols = ['StartupName', 'CityLocation', 'IndustryVertical']

    for col in text_cols:
        df[col] = (
            df[col]
            .astype(str)
            .str.strip()
            .str.lower()
        )
        df = df[df[col] != 'nan']

    return df


@st.cache_data
def load_investor_data():
    df_exp = pd.read_csv("data/startup_funding_investors_cleansed.csv")

    # Ensure Date is datetime
    df_exp['Date'] = pd.to_datetime(df_exp['Date'], errors='coerce')

    # ✅ FIX: Clean Investors_clean column
    df_exp['Investors_clean'] = (
        df_exp['Investors_clean']
        .astype(str)
        .str.strip()
        .str.lower()
    )

    # ✅ Remove invalid / empty investor names
    df_exp = df_exp[df_exp['Investors_clean'] != 'nan']

    return df_exp