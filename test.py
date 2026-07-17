import streamlit as st

st.title("Test App")

st.write("Hello!")

if st.button("Click Me"):
    st.success("Button works!")