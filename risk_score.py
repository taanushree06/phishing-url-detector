def calculate_risk(probability, domain_age):
    score = probability * 100

    # If domain is very new → increase risk
    if domain_age != -1 and domain_age < 30:
        score += 20

    return min(score, 100)