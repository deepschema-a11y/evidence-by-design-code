"""fairness.py - approval and error rates by group."""
def rates(rows):
    out = {}
    for g, approved, would_repay in rows:
        s = out.setdefault(g, {"n": 0, "appr": 0, "good": 0, "good_declined": 0})
        s["n"] += 1
        s["appr"] += approved
        s["good"] += would_repay
        s["good_declined"] += would_repay and not approved
    return {g: {"approval": round(s["appr"] / s["n"], 3),
                "good_but_declined": round(s["good_declined"] / max(s["good"], 1), 3)}
            for g, s in out.items()}

if __name__ == "__main__":
    rows = [("A", 1, 1)] * 70 + [("A", 0, 1)] * 10 + [("A", 0, 0)] * 20
    rows += [("B", 1, 1)] * 50 + [("B", 0, 1)] * 25 + [("B", 0, 0)] * 25
    print(rates(rows))
