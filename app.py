import streamlit as st
import pandas as pd
import joblib

# Load saved models and data
scaler = joblib.load('scaler.pkl')
kmeans = joblib.load('kmeans.pkl')
product_similarity_df = pd.read_pickle('x_small_product_similarity_df.pkl')

st.set_page_config(page_title="Shopper Spectrum", layout="centered")

st.title("Shopper Spectrum: Customer Segmentation & Product Recommendations")

# Customer Segmentation Section
st.header("Customer Segmentation")
st.markdown("Enter the RFM (Recency, Frequency, Monetary) values to predict the customer segment.")

recency = st.number_input("Recency (days since last purchase):", min_value=0)
frequency = st.number_input("Frequency (number of transactions):", min_value=0)
monetary = st.number_input("Monetary Value (total spend):", min_value=0.0, format="%.2f")

if st.button("Predict Customer Segment"):
    test_df = pd.DataFrame([[recency, frequency, monetary]], columns=["Recency", "Frequency", "Monetary"])
    test_scaled = scaler.transform(test_df)
    label = kmeans.predict(test_scaled)
    st.success(f"Predicted Customer Segment: {label}")

# Product Recommendation Section
st.header("Product Recommendation")
st.markdown("Enter a Product Code (StockCode) to get the top 5 similar products.")

product_code = st.text_input("Product Code (StockCode):").strip()

if st.button("Show Recommendations"):
    if product_code in product_similarity_df.columns:
        similar_products = product_similarity_df[product_code].sort_values(ascending=False)[1:6]
        st.write("**Top 5 similar products:**")
        for prod in similar_products.index:
            st.write(prod)
    else:
        st.error("Product code not found in similarity matrix. Please check the code and try again.")

st.markdown("---")
st.caption("Shopper Spectrum Demo | Developed by Siddhartha Ram Konasani")

