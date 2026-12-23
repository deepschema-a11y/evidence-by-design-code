"""decision_index.py - decisions that mention a risk or feature."""
def find(decisions, term):
    return [d["id"] for d in decisions
            if term.lower() in (d["decision"] + " " + d["reason"]).lower()]

if __name__ == "__main__":
    ds = [{"id": "D-007", "decision": "route thin-file applicants to review", "reason": "few outcomes"},
          {"id": "D-008", "decision": "drop postcode", "reason": "proxy"}]
    print(find(ds, "thin-file"))
