class DummyModel:
    def predict_proba(self, X):
        return [[0.4, 0.6]]

model = DummyModel()

def extract_features(url):
    return [len(url)]

def calculate_risk_score(url):
    return 1

def whois_check(url):
    return "Unknown"