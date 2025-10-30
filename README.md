
# Shopper Spectrum

Shopper Spectrum is an end-to-end customer segmentation and product recommendation tool.
Built during an AI internship, it leverages RFM clustering and two types of recommenders:
1. Content-based (cosine similarity on product descriptions)
2. Collaborative filtering (user-product matrix)

## Features

- RFM-based customer segmentation using KMeans
- Silhouette and inertia score evaluation
- Recommender that takes product name input and suggests 5 similar products
- RFM input to predict customer segment (via Streamlit app)

## Tech Stack
Python, Pandas, Scikit-learn, Streamlit, Joblib, Matplotlib

## How to Run

1. Install requirements:
```
pip install -r requirements.txt
```
2. Run the Streamlit app:
```
streamlit run app.py
```

## Demo
[Include your recorded demo video link here]
