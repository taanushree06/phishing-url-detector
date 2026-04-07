import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pickle

from features import extract_features

# Load dataset
df = pd.read_csv("dataset.csv")
print(df.columns)


# 🔥 IMPORTANT LINE (add here)
urls = df['url']

df['type'] = df['type'].map({
    'benign': 0,
    'phishing': 1,
    'malware': 1,
    'defacement': 1
})

# 🔥 REMOVE NaN rows
df = df.dropna()

y = df['type']   # output labels

# Extract features from URLs
X = []

for url in urls:
    X.append(extract_features(url))

# Convert to DataFrame
X = pd.DataFrame(X)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# Test accuracy
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained & saved!")