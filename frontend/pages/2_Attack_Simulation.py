import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

st.title("⚡ Attack Simulation")

# Sidebar Controls
st.sidebar.header("Attack Configuration")

dataset = st.sidebar.selectbox(
    "Dataset",
    [
        "CICIDS2018",
        "CICIDS2019",
        "ADFA-LD"
    ]
)

attacks = st.sidebar.multiselect(
    "Select Attacks",
    [
        "GAN",
        "ZOO",
        "KDE",
        "DeepFool"
    ],
    default=["GAN"]
)

attack_ratio = st.sidebar.slider(
    "Attack Ratio",
    1,
    25,
    5
)

# Metrics
col1, col2 = st.columns(2)

with col1:
    st.metric("Baseline Accuracy", "99.8%")

with col2:
    st.metric("After Attack", "63.5%")

# Graph
attack_data = pd.DataFrame({
    "Attack": ["GAN", "ZOO", "KDE", "DeepFool"],
    "Accuracy": [68, 59, 63, 52]
})

fig = px.bar(
    attack_data,
    x="Attack",
    y="Accuracy",
    text="Accuracy",
    template="plotly_dark",
    title="Attack Impact on IDS"
)

st.plotly_chart(fig, use_container_width=True)