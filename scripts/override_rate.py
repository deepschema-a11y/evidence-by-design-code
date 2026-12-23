"""override_rate.py - share of scored cases where the officer departed."""
def rate(events):
    scored = {e["id"] for e in events if e["event"] == "decision.scored"}
    over = {e["of"] for e in events if e["event"] == "decision.overridden"}
    return round(len(scored & over) / max(len(scored), 1), 3)

if __name__ == "__main__":
    ev = [{"event": "decision.scored", "id": i} for i in range(400)]
    ev += [{"event": "decision.overridden", "of": i} for i in range(0, 400, 23)]
    print(rate(ev))
