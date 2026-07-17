import streamlit as st
import base64

def header_home():
    # Read and encode the logo
    with open("logo.png", "rb") as image_file:
        encoded = base64.b64encode(image_file.read()).decode()

    # Display centered logo and title
    st.markdown(
        f"""
        <div style="text-align: center; margin-top: 20px;">
            <img src="data:image/png;base64,{encoded}"
                 width="150"
                 style="display: block; margin: 0 auto;">
            <h1 style='text-align: center; color: #D5F3D8;'>   Attend AI</h1>
        </div>
        """,
        unsafe_allow_html=True,
    )