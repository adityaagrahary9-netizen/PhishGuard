
from urllib.parse import urlparse
import ipaddress
import re


def analyze_url(raw_url):
    raw_url = raw_url.strip()

    if not raw_url:
        raise ValueError("Please enter a URL.")

    if len(raw_url) > 2048:
        raise ValueError("URL is too long.")

    if not re.match(r"^https?://", raw_url, re.I):
        raw_url = "https://" + raw_url

    parsed = urlparse(raw_url)

    if parsed.scheme not in ("http", "https"):
        raise ValueError("Only HTTP and HTTPS URLs are supported.")

    if not parsed.hostname:
        raise ValueError("Invalid URL format.")

    hostname = parsed.hostname.lower()

    score = 0
    findings = []

    def flag(points, message):
        nonlocal score
        score += points
        findings.append(message)

    if parsed.scheme == "http":
        flag(10, "Uses unencrypted HTTP.")

    try:
        ipaddress.ip_address(hostname)
        flag(20, "Uses an IP address instead of a domain.")
    except ValueError:
        pass

    if len(raw_url) > 100:
        flag(10, "Unusually long URL.")

    if hostname.count(".") >= 4:
        flag(10, "Contains many subdomains.")

    if "@" in parsed.netloc:
        flag(20, "Contains an @ symbol in the authority.")

    suspicious_words = [
        "login", "verify", "account",
        "secure", "update", "password", "banking"
    ]

    matched_words = [
        word for word in suspicious_words
        if word in raw_url.lower()
    ]

    if matched_words:
        flag(
            min(20, len(matched_words) * 5),
            "Contains suspicious keywords: "
            + ", ".join(matched_words)
        )

    if raw_url.count("-") >= 4:
        flag(10, "Contains many hyphens.")

    score = min(score, 100)

    if score >= 50:
        category = "High Risk"
    elif score >= 25:
        category = "Suspicious"
    else:
        category = "Low Risk"

    if not findings:
        findings.append(
            "No configured suspicious indicators were detected."
        )

    return {
        "url": raw_url,
        "hostname": hostname,
        "score": score,
        "category": category,
        "findings": findings
    }
