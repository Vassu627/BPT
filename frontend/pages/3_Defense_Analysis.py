import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

st.title("🛡️ Defense Analysis")

col1, col2 = st.columns(2)

with col1:
    st.metric("After Attack", "63.5%")

with col2:
    st.metric("After Defense", "88.4%")

# Defense Graph
defense_data = pd.DataFrame({
    "Stage": [
        "Before Attack",
        "After Attack",
        "After Defense"
    ],
    "Accuracy": [
        99.8,
        63.5,
        88.4
    ]
})

fig = px.line(
    defense_data,
    x="Stage",
    y="Accuracy",
    markers=True,
    template="plotly_dark",
    title="Defense Recovery"
)

st.plotly_chart(fig, use_container_width=True)

# Pie Chart
pie_data = pd.DataFrame({
    "Category": ["Benign", "Malicious"],
    "Count": [78, 22]
})

fig2 = px.pie(
    pie_data,
    names="Category",
    values="Count",
    template="plotly_dark",
    title="Traffic Classification"
)

st.plotly_chart(fig2, use_container_width=True)