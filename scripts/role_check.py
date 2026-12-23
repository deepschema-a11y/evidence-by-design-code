"""role_check.py - events that may change your role."""
TRIGGERS = {"rebranded", "substantial_modification", "new_high_risk_purpose"}

def review_needed(changes):
    return sorted(TRIGGERS & set(changes))

if __name__ == "__main__":
    print(review_needed(["ui_update", "new_high_risk_purpose"]))
