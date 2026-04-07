import streamlit as st
import pickle
from features import extract_features
from whois_checker import get_domain_age
from risk_score import calculate_risk

# Load model
model = pickle.load(open("model.pkl", "rb"))

st.title("🔐 Phishing URL Detector")

url = st.text_input("Enter URL")

if st.button("Check"):
    if url:
        try:
            # Extract features
            features = extract_features(url)

            # Prediction
            prediction = model.predict([features])[0]
            probability = model.predict_proba([features])[0][1]

            # WHOIS
            domain_age = get_domain_age(url)

            # Risk score
            risk = calculate_risk(probability, domain_age)

            # Output
            if prediction == 1:
                st.error("⚠️ Phishing Website Detected!")
            else:
                st.success("✅ Legitimate Website")

            st.subheader("Details")
            st.write(f"Risk Score: {int(risk)} / 100")
            st.write(f"Domain Age: {domain_age} days")

        except:
            st.error("Error processing URL")

    else:
        st.warning("Please enter a URL")