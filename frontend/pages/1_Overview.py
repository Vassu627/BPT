import streamlit as st

st.set_page_config(layout="wide")

st.title("📘 Project Overview")

st.markdown("""
## About the Project

This framework demonstrates:

- Adversarial attacks on IDS systems
- Impact analysis of attacks
- Defense recovery evaluation
- Comparative visualization of attack techniques

## Implemented Attacks

- GAN
- ZOO
- KDE
- DeepFool

## Defense Technique

- Adversarial Training
""")

st.image(
    "https://miro.medium.com/v2/resize:fit:1400/1*xFF6qN2mMYJ4M2q5l1A4bg.png",
    caption="Adversarial Learning Pipeline"
)