import re
from email import message_from_string

def analyze_email(raw_email):
    msg = message_from_string(raw_email)
    score = 0

    # Header analysis
    if "Reply-To" in msg and msg["Reply-To"] != msg["From"]:
        score += 20

    # URL inspection
    urls = re.findall(r'https?://\S+', raw_email)
    for url in urls:
        if re.search(r'bit\.ly|tinyurl|login|verify', url):
            score += 30

    # Regex phishing keywords
    keywords = ["urgent", "verify", "account suspended", "click below"]
    for word in keywords:
        if word in raw_email.lower():
            score += 10

    return score

if __name__ == "__main__":
    sample_email = "Urgent! Click below to verify your account https://bit.ly/test"
    risk_score = analyze_email(sample_email)
    print(f"Phishing Risk Score: {risk_score}")