"""score_risk.py - a simple ordering for review, not a verdict."""
L = {"rare": 1, "possible": 2, "likely": 3}
S = {"low": 1, "medium": 2, "high": 3}

def order(risks):
    return sorted(risks, key=lambda r: -(L[r["likelihood"]] * S[r["severity"]]))

if __name__ == "__main__":
    rs = [{"id": "R-1", "likelihood": "likely", "severity": "low"},
          {"id": "R-2", "likelihood": "possible", "severity": "high"}]
    print([r["id"] for r in order(rs)])
