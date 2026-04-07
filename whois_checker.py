import whois
from datetime import datetime

def get_domain_age(url):
    try:
        domain_info = whois.whois(url)

        creation_date = domain_info.creation_date

        # If multiple dates → take first
        if isinstance(creation_date, list):
            creation_date = creation_date[0]

        if creation_date is None:
            return -1

        age = (datetime.now() - creation_date).days
        return age

    except:
        return -1