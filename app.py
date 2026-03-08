import streamlit as st
import pandas as pd

st.title("Capstone Project Dashboard")

uploaded_file = st.file_uploader("Upload CSV dataset")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    
    st.write("Dataset Preview")
    st.dataframe(df)

    st.write("Order Status Distribution")

    status_counts = df["order_status"].value_counts()

    st.bar_chart(status_counts)


    df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])

    orders_per_year = df.groupby(df["order_purchase_timestamp"].dt.year).size()

    st.write("Orders Per Year")
    st.line_chart(orders_per_year)


    df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])

    orders_per_month = df.groupby(df["order_purchase_timestamp"].dt.month).size()

    st.write("Orders Per Month")
    st.line_chart(orders_per_month)