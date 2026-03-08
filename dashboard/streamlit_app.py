import streamlit as st
import matplotlib.pyplot as plt
from src.predict import predict_sales

st.set_page_config(
    page_title="Ecommerce Sales Forecast",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Ecommerce Sales Forecasting Dashboard")

st.markdown(
"Predict online store sales using Machine Learning and historical ecommerce transaction data."
)

st.sidebar.header("Prediction Inputs")

quantity = st.sidebar.slider(
    "Product Quantity",
    1,
    100,
    5
)

unit_price = st.sidebar.slider(
    "Unit Price",
    1.0,
    100.0,
    20.0
)

day = st.sidebar.slider(
    "Day",
    1,
    31,
    10
)

month = st.sidebar.slider(
    "Month",
    1,
    12,
    6
)

year = st.sidebar.slider(
    "Year",
    2010,
    2025,
    2011
)

day_of_week = st.sidebar.slider(
    "Day of Week (0=Monday)",
    0,
    6,
    3
)

predict_button = st.sidebar.button("Predict Revenue")

if predict_button:

    revenue = predict_sales(
        quantity,
        unit_price,
        day,
        month,
        year,
        day_of_week
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Predicted Revenue",
            f"${revenue:,.2f}"
        )

    with col2:
        st.metric(
            "Estimated Orders",
            int(quantity)
        )

    with col3:
        st.metric(
            "Estimated Profit",
            f"${revenue*0.3:,.2f}"
        )

    st.divider()

    st.subheader("📈 Sales Trend Simulation")

    values = [
        revenue*0.8,
        revenue*0.9,
        revenue,
        revenue*1.1,
        revenue*1.05
    ]

    labels = [
        "Day -2",
        "Day -1",
        "Today",
        "Day +1",
        "Day +2"
    ]

    fig, ax = plt.subplots()

    ax.plot(labels, values, marker="o")

    ax.set_title("Predicted Revenue Trend")

    ax.set_ylabel("Revenue")

    st.pyplot(fig)

    st.divider()

    st.subheader("📊 Business Insight")

    if revenue > 500:
        st.success(
            "High demand expected. Increase stock levels."
        )

    elif revenue > 200:
        st.info(
            "Moderate demand predicted."
        )

    else:
        st.warning(
            "Low sales expected. Consider marketing promotions."
        )

else:

    st.info("Use the sidebar to generate a revenue forecast.")