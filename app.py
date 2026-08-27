import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("Tips Analysis")
df=sns.load_dataset('tips')
st.dataframe(df)

fig, ax = plt.subplots(figsize=(10,6))
sns.scatterplot(data=df,x='total_bill',y='tip', ax=ax)
st.pyplot(fig)