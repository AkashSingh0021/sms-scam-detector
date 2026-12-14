import re
from urllib.parse import urlparse

SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "cutt.ly", "is.gd"}

def check_url(url):
    if "://" not in url:
        url = "http://" + url
    try:
        p = urlparse(url)
        host = p.hostname or ""
    except ValueError:
        return ["Link ka format kharab hai"]
    reasons = []
    if re.fullmatch(r"[\d.]+", host):
        reasons.append("Domain ki jagah IP address")
    if "@" in p.netloc:
        reasons.append("Link mein @ sign")
    if host in SHORTENERS:
        reasons.append("Short link")
    if host.count("-") >= 2 or host.count(".") >= 3:
        reasons.append("Ajeeb domain")
    if p.scheme == "http":
        reasons.append("HTTPS nahi hai")
    return reasons