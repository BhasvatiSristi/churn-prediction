# Churn Prediction App

This project builds a customer churn prediction system for a telecom-like dataset and exposes it through a Streamlit web app. The app predicts whether a customer is likely to churn based on demographic and account-related features.

## Overview

The workflow includes:
- Data cleaning and preprocessing in the notebooks folder
- Exploratory data analysis (EDA)
- Model training and evaluation
- A trained preprocessing scaler and machine learning model
- A Streamlit frontend for real-time prediction

## Project Structure

- app.py: Streamlit web app for making predictions
- data/raw/customer_churn_data.csv: original raw dataset
- data/processed/cleaned_data.csv: cleaned dataset
- data/processed/encoded_data.csv: encoded/preprocessed dataset used for modeling
- models/model.pkl: trained churn prediction model
- models/scaler.pkl: fitted scaler used to transform input features
- notebooks/: Jupyter notebooks for cleaning, EDA, and model training
- requirements.txt: Python dependencies

## Tech Stack

- Python
- pandas
- numpy
- scikit-learn
- Streamlit
- matplotlib and seaborn
- joblib

## Installation

1. Clone the repository
2. Create and activate a virtual environment
3. Install the dependencies:

```bash
pip install -r requirements.txt
```

## Running the App

Start the Streamlit app with:

```bash
streamlit run app.py
```

The app will open in your browser, where you can enter customer details and receive a churn prediction.

## Dataset

The project uses customer-related features such as:
- Age
- Gender
- Tenure
- Monthly Charges
- Contract Type
- Total Charges
- Tech Support
- Internet Service

These features are processed and encoded before being passed to the trained model.

## Model Workflow

The notebooks in the notebooks folder show the complete machine learning pipeline:
1. Load and clean the data
2. Explore patterns in the dataset
3. Encode categorical variables
4. Train and evaluate a classification model
5. Save the trained model and scaler for deployment

## Notes

- The app uses the saved model and scaler from the models folder.
- The current frontend is designed to preserve the existing prediction logic while providing a cleaner user interface.
