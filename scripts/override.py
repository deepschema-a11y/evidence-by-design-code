"""override.py - record an override with a reason."""
REASONS = {"documents_contradict", "outside_range", "new_information", "other"}

def override(event_id, officer, new_decision, reason, note=""):
    if reason not in REASONS:
        raise ValueError("unknown reason")
    if reason == "other" and len(note) < 10:
        raise ValueError("explain the reason")
    return {"event": "decision.overridden", "of": event_id, "by": officer,
            "decision": new_decision, "reason": reason, "note": note}

if __name__ == "__main__":
    print(override("e-1", "off-17", "approve", "documents_contradict"))
