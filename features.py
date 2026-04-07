import tldextract

def extract_features(url):
    features = []

    # 1. URL length
    features.append(len(url))

    # 2. HTTPS
    features.append(1 if "https" in url else 0)

    # 3. @ symbol
    features.append(1 if "@" in url else 0)

    # 4. Hyphen
    features.append(1 if "-" in url else 0)

    # 5. Count dots
    features.append(url.count('.'))

    # 6. Subdomain length
    ext = tldextract.extract(url)
    features.append(len(ext.subdomain))

    # 7. Suspicious words
    suspicious_words = ['login', 'verify', 'bank', 'secure']
    count = 0
    for word in suspicious_words:
        if word in url:
            count += 1
    features.append(count)

    return features
