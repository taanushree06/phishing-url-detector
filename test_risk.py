from risk_score import calculate_risk

probability = 0.8   # 80% phishing
domain_age = 10     # very new

risk = calculate_risk(probability, domain_age)

print("Risk Score:", risk)