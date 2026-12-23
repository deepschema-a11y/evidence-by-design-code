"""six.py - answer the six questions honestly."""
Q = ["purpose", "reconstruct", "worst_risk_test", "stop", "last_change", "detect_in_week"]

def score(answers):
    return f"{sum(answers.get(q, False) for q in Q)}/6", [q for q in Q if not answers.get(q)]

if __name__ == "__main__":
    print(score({"purpose": True, "stop": True, "last_change": True, "reconstruct": False}))
