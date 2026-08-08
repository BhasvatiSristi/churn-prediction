import streamlit as st
import joblib
import numpy as np

st.set_page_config(page_title="Churn Prediction App", page_icon="📊", layout="centered")

scaler = joblib.load("./models/scaler.pkl")
model = joblib.load("./models/model.pkl")

st.markdown(
    """
    <style>
    .main {
        padding-top: 1rem;
    }
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    .hero {
        background: linear-gradient(135deg, #0f172a, #2563eb);
        padding: 1.5rem 1.5rem;
        border-radius: 16px;
        color: white;
        margin-bottom: 1rem;
    }
    .card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 1rem 1rem;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
        margin-bottom: 1rem;
    }
    div[data-testid="stNumberInput"] label,
    div[data-testid="stSelectbox"] label {
        font-weight: 600;
    }
    .stButton > button {
        width: 100%;
        border-radius: 10px;
        padding: 0.65rem 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
        <h1 style="margin:0; font-size:2rem;">📈 Churn Prediction App</h1>
        <p style="margin:0.4rem 0 0 0; font-size:1rem; opacity:0.95;">
            Estimate whether a customer is likely to churn based on their profile.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="card">', unsafe_allow_html=True)
st.write("Complete the customer details below to get a prediction.")

col1, col2 = st.columns(2)
with col1:
    age = st.number_input("Age", min_value=18, max_value=100, value=30)
    tenure = st.number_input("Tenure (in months)", min_value=0, max_value=130, value=12)
    monthly_charges = st.number_input("Monthly Charges", min_value=0.0, max_value=2000.0, value=70.0)

with col2:
    gender = st.selectbox("Gender", options=["Male", "Female"])
    contract_type = st.selectbox("Contract Type", options=["Month-to-month", "One year", "Two year"])
    total_charges = st.number_input("Total Charges", min_value=0.0, max_value=20000.0, value=2000.0)

col3, col4 = st.columns(2)
with col3:
    tech_support = st.selectbox("Tech Support", options=["Yes", "No"])
with col4:
    internet_service = st.selectbox("Internet Service", ["No Service", "DSL", "Fiber Optic"])

st.markdown("</div>", unsafe_allow_html=True)

pred_button = st.button("Predict Churn", use_container_width=True)

if pred_button:
    if gender == "Male":
        gender_encoded = 1
    else:
        gender_encoded = 0

    if contract_type == "Month-to-month":
        contract_encoded = 0
    elif contract_type == "One year":
        contract_encoded = 1
    else:
        contract_encoded = 2

    if tech_support == "Yes":
        tech_support_encoded = 1
    else:
        tech_support_encoded = 0

    internet_dsl = 0
    internet_fiber = 0

    if internet_service == "DSL":
        internet_dsl = 1
    elif internet_service == "Fiber Optic":
        internet_fiber = 1

    input_data = np.array(
        [[age, gender_encoded, tenure, monthly_charges, contract_encoded, total_charges, tech_support_encoded, internet_dsl, internet_fiber]]
    )
    input_data = scaler.transform(input_data)

    prediction = model.predict(input_data)[0]
    prediction_proba = model.predict_proba(input_data)[0][1]
    predicted = "Churn" if prediction == 1 else "Not Churn"

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Prediction Result")
    if predicted == "Churn":
        st.error(f"Prediction: {predicted}")
    else:
        st.success(f"Prediction: {predicted}")
    st.metric("Churn Probability", f"{prediction_proba:.2%}")
    st.markdown("</div>", unsafe_allow_html=True)
else:
    st.info("Please enter the customer details and click on 'Predict Churn' to get the prediction.")
