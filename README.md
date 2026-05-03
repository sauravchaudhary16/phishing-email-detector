## Phishing Email Detector (Python)

### Project Overview
This tool performs static analysis on email bodies to identify common indicators of phishing. Instead of relying on a single "red flag," it uses a weighted scoring system to evaluate risk levels based on linguistic triggers and structural anomalies in URLs.

### Core Features
*   **Weighted Keyword Analysis:** Goes beyond a simple word search by assigning different "risk weights" to specific terms (e.g., "password" carries more weight than "account").
*   **Regex-Based URL Extraction:** Automatically identifies and isolates all hyperlinks within the text for individual inspection.
*   **Domain Anomaly Detection:** Flags URLs that use IP addresses instead of domain names or contain suspicious subdomains.
*   **Risk Scoring:** Calculates a total threat score to categorize the email as **Low**, **Medium**, or **High** risk.

### Logic & Implementation
The script processes input through a three-stage pipeline:

1.  **Lexical Analysis:** Scans for high-pressure vocabulary ("Urgent," "Action Required," "Suspicious Activity") using the `re` module for case-insensitive matching.
2.  **Structural Inspection:** Uses regular expressions to find URI patterns. It specifically looks for `http` vs `https` and flags non-standard port usage.
3.  **Heuristic Scoring:**
    *   **Keyword hit:** +2 points
    *   **Unsecured link (HTTP):** +3 points
    *   **IP-based URL:** +5 points

### Technical Stack
*   **Language:** Python 3.x
*   **Primary Library:** `re` (Regular Expressions) for pattern matching and string parsing.

### Critical Analysis: The Reality Check
Since the goal is to be logical and direct, here are the flaws in this current approach that you should address in your "Future Improvements" or during an interview:

*   **The "Obfuscation" Problem:** Modern attackers don't just write "[http://fake-link.com](http://fake-link.com)." They use URL shorteners (bit.ly), open redirects, or "homograph attacks" (using Cyrillic characters that look like Latin letters). A simple keyword/URL scraper won't catch these.
*   **Context Blindness:** A legitimate email from a bank might include the word "Urgent" and "Account." Your script needs a "Whitelisting" feature for known-good domains to reduce false positives.
*   **Encoding:** Many phishing emails use Base64 encoding or HTML entities to hide their keywords from simple scrapers.

### Roadmap for Robustness
*   **Entropy Calculation:** Add a function to check for high-entropy (random-looking) subdomains, which usually indicate algorithmically generated malicious links.
*   **API Integration:** Connect the script to the **VirusTotal** or **Google Safe Browsing** API to check URLs against real-time blacklists.
*   **Header Analysis:** Real phishing detection happens in the email headers (SPF, DKIM, DMARC records), not just the body text.
### 📸 Sample Output

#### Input

```
Subject: URGENT: Verify Your Bank Account

Dear Customer,

We noticed unusual activity in your account. Please verify immediately.

Click here: http://secure-bank-login-alert.com
```

#### Output

```
Result: ⚠️ High Risk (Possible Phishing)
```

![Screenshot](screenshot.png)


---

**Execution Command:**
`python phishing_detector.py`

**Created by:** Saurav Chaudhary