from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import shap
import pandas as pd

# Load the dataset
data = pd.read_csv('phishing_data.csv')

X = data[['feature1', 'feature2', 'feature3']]  # Replace with valid column names
y = data['label']

# Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Evaluate the model
y_pred = model.predict(X_test)
print(f'Accuracy: {accuracy_score(y_test, y_pred)}')

# SHAP analysis
explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(X_test)
shap.summary_plot(shap_values[1], X_test)  # Assuming class '1' is phishing

import whois

def calculate_risk_score(proba):
    return int(proba * 100)

def whois_check(url):
    domain = whois.whois(url)
    return domain

# Example WHOIS check
domain_info = whois_check('example.com')
print(domain_info)
