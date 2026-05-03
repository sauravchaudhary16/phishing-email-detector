import re

def check_phishing(email_text):
    score = 0

    # Suspicious keywords
    keywords = ["urgent", "verify", "bank", "password", "click here", "login", "otp"]
    for word in keywords:
        if word in email_text.lower():
            score += 1

    # Check for links
    if "http://" in email_text or "https://" in email_text:
        score += 2

    # Check for random-looking URLs
    urls = re.findall(r'https?://\S+', email_text)
    for url in urls:
        if "@" in url or "-" in url:
            score += 1

    # Final result
    if score >= 3:
        return "⚠️ Suspicious Email (Possible Phishing)"
    else:
        return "✅ Safe Email"

# User input
email = input("Paste email content:\n")
result = check_phishing(email)

print("\nResult:", result)