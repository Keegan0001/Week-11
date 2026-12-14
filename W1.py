import streamlit as st

st.title("Ops Console")
st.write("This app monitors real repository data.")

slider = st.slider("slider")
st.write(slider)

if "count" not in st.session_state:
    st.session_state.count = 100

if st.button("Subtract one"):
    st.session_state.count -= 1

st.write("Total:", st.session_state.count)

name = st.text_input("Your name")

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1

st.write("Total:", st.session_state.count)