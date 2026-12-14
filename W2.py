import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "name": ["John", "Abigail", "Michael"],
    "age": [12, 35, 85]
})
                            
st.dataframe(df)            
st.table(df.head(2))        
st.metric("Devices online", 11, delta=-1)

underage_count = (df["age"] < 18).sum()

if underage_count:
    st.warning(f"{underage_count} users are underage!")
else:
    st.success("No underage users.")


slider = st.slider("Age Filter")
st.table(df.loc[df["age"] > slider])  

name_input = st.text_input("Name")
st.table(df.loc[df["name"] == name_input]) 

df = pd.DataFrame({
    "day": pd.date_range("2026-01-01", periods=10),
    "city": ["Leeds", "York"] * 5,
    "sales": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17],
})

cities = sorted(df["city"].unique())
chosen = st.multiselect("Cities", cities, default=cities)
minimum = st.number_input("Minimum sales", min_value=0, value=0, step=1)

filtered = df[df["city"].isin(chosen) & (df["sales"] >= minimum)]
st.metric("Rows shown", len(filtered))

if filtered.empty:
    st.warning("No rows match these filters.")
else:
    st.line_chart(filtered.set_index("day")["sales"])