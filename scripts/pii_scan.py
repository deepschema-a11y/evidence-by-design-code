"""pii_scan.py - obvious personal data in log lines."""
import re

PATTERNS = {"email": r"[\w.+-]+@[\w-]+\.\w+", "iban": r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b"}

def scan(lines):
    return [(n, k) for n, l in enumerate(lines, 1) for k, p in PATTERNS.items() if re.search(p, l)]

if __name__ == "__main__":
    print(scan(["scored app-1", "user anna@example.org failed",
                "payout to NL91ABNA0417164300"]))
