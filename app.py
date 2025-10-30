import streamlit as st
import pandas as pd
import joblib
import os
import streamlit as st
import pandas as pd
import joblib
import os

# Load models and data
try:
    rfm_model = joblib.load("models/rfm_model.pkl")
    similarity_matrix = joblib.load("models/similarity_matrix.pkl")
    product_lookup = pd.read_csv("data/online_retail.csv", encoding="ISO-8859-1")
except FileNotFoundError as fnf:
    st.error(f"❌ Missing file: {fnf}")
    st.stop()
except Exception as e:
    st.error(f"❌ Error loading files: {e}")
    st.stop()





    st.set_page_config(page_title="Shopper Spectrum", layout="centered")

st.title("🛍️ Shopper Spectrum")
st.write("AI-powered customer segmentation and product recommendation tool.")

tab1, tab2 = st.tabs(["📦 Product Recommender", "👤 Customer Segment Predictor"])

# Tab 1: Product Recommender
with tab1:
    product_name = st.text_input("Enter a product name (e.g., WHITE MUG)").strip().upper()

    if product_name:
        # Filter products safely
        matches = product_lookup[product_lookup["Description"].str.upper() == product_name]

        if not matches.empty:
            idx = matches.index[0]
            scores = list(enumerate(similarity_matrix[idx]))
            scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:6]
            recommended = [product_lookup.iloc[i[0]]["Description"] for i in scores]
            st.subheader("🔁 Similar Products:")
            for prod in recommended:
                st.write(f"✔️ {prod}")
        else:
            st.warning("Product not found. Try with an exact name from the dataset.")

# Tab 2: Customer Segment Predictor
with tab2:
    st.markdown("### Enter Customer RFM Values")
    recency = st.slider("Recency (days ago)", 1, 365, 30)
    frequency = st.slider("Frequency (orders)", 1, 50, 5)
    monetary = st.slider("Monetary (₹)", 100, 5000, 1000)

    if st.button("Predict Segment"):
        input_df = pd.DataFrame([[recency, frequency, monetary]], columns=["Recency", "Frequency", "Monetary"])
        cluster = rfm_model.predict(input_df)[0]
        st.success(f"🧠 Predicted Customer Cluster: {cluster}")
