# Shopper Spectrum: Customer Segmentation and Product Recommendations in E-Commerce

## Live Streamlit App

Shopper Spectrum App – Live Demo:
(https://sid-shopper-spectrum-app.streamlit.app/)

## Project Overview

Shopper Spectrum is an end-to-end data analytics and machine learning project designed to help online retailers better understand their customers and improve marketing strategies. The project performs:

- **Customer segmentation** using RFM (Recency, Frequency, Monetary) analysis coupled with clustering (KMeans),
- **Product recommendations** via item-based collaborative filtering leveraging purchase similarity data,
- Deployment of an interactive **Streamlit web application** for real-time segmentation prediction and personalized product recommendations.

The ultimate goal is to enable targeted marketing, improved customer retention, and increased sales by transforming raw transactional data into actionable insights.

---

## Features

- Cleans and preprocesses real-world e-commerce transactional data.
- Calculates RFM metrics per customer to capture shopping behavior.
- Uses clustering to segment customers into meaningful groups.
- Implements item-based collaborative filtering to recommend similar products.
- Interactive Streamlit app combining segmentation and recommendation modules.
- Easy local setup and cloud deployment supported.

---

## Dataset

The dataset used contains typical online retail transactions with the following fields:

- InvoiceNo, StockCode (product code), Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country.

> **Note:** Dataset not included in this repo due to size and privacy. Please upload your dataset in the expected CSV format following the project instructions.

---

## Installation

### Prerequisites

- Python 3.8+
- pip package manager

### Required Python Packages

Install dependencies via pip:

pip install -r requirements.txt


Sample `requirements.txt` includes:

streamlit
pandas
numpy
scikit-learn
joblib


---

## Usage

### 1. Clone the repository


### 2. Place your dataset CSV and trained model files

- Add your transaction dataset CSV to the project folder if you want to run preprocessing and training locally.
- Alternatively, use pre-trained model files (`scaler.pkl`, `kmeans.pkl`, and `x_small_product_similarity_df.pkl`) provided or generated via the notebook.

### 3. Run the Streamlit app locally

streamlit run app.py

Access the app at `http://localhost:8501` in your browser.

### 4. Deploy on Streamlit Community Cloud (Optional)

Push your repo to GitHub and deploy at [Streamlit Cloud](https://streamlit.io/cloud) for live hosting and sharing.

---

## Project Structure

├── app.py # Streamlit web application
├── scaler.pkl # Saved scaler model (StandardScaler)
├── kmeans.pkl # Trained K-Means clustering model
├── product_similarity_df.pkl # Pickled product similarity matrix
├── Shopper-Spectrum.ipynb # Project notebook with code and explanation
├── requirements.txt # Python packages required
└── README.md # Project documentation (this file)


---

## Workflow Summary

- Data loading and cleaning using pandas.
- Feature engineering with RFM metrics.
- Clustering customers with KMeans.
- Building item similarity matrix for collaborative filtering.
- Interactive app development with Streamlit.
- Local testing and cloud deployment.

---

## Author

Siddhartha Ram Konasani
LinkedIn: https://www.linkedin.com/in/siddhartha-ram-konasani/
mail: siddharthakonasani.77@gmail.com
---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Contact

For questions or suggestions, please reach out via siddharthakonasani.77@gmail.com

---

Thank you for exploring Shopper Spectrum! Your feedback and contributions are welcome.


