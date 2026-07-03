import streamlit as st
import pandas as pd

st.title("BACE1 Virtual Screening Dashboard")

df = pd.read_csv('results/ranked_hits.csv')
st.dataframe(df)

st.bar_chart(df.set_index('ligand')['binding_affinity'].head(20))
