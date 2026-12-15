import streamlit as st
import base64


def get_image_base64():
    with open("shraddha.png", "rb") as image_file:
        return base64.b64encode(image_file.read()).decode()


def footer_home():
    logo = get_image_base64()

    st.markdown(f"""
        <div style="
            margin-top:2rem;
            display:flex;
            gap:6px;
            justify-content:center;
            align-items:center;
        ">
            <p style="font-weight:bold; color:white;">
                Created with ❤️ by
            </p>
            <img src="data:image/png;base64,{logo}"
                 style="max-height:50px; width:100;" />
        </div>
    """, unsafe_allow_html=True)


def footer_dashboard():
    logo = get_image_base64()

    st.markdown(f"""
        <div style="
            margin-top:2rem;
            display:flex;
            gap:6px;
            justify-content:center;
            align-items:center;
        ">
            <p style="font-weight:bold; color:black;">
                Created with ❤️ by
            </p>
            <img src="data:image/png;base64,{logo}"
                 style="max-height:25px; width:auto;" />
        </div>
    """, unsafe_allow_html=True)