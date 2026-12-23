"""retention.py - stores below the legal floor or without a reason."""
def problems(schedule, floor=183, log_stores=("decision_events",)):
    out = []
    for name, s in schedule.items():
        if name in log_stores and s["keep_days"] < floor:
            out.append((name, "below six months"))
        if not s.get("reason"):
            out.append((name, "no reason"))
    return out

if __name__ == "__main__":
    print(problems({"decision_events": {"keep_days": 90, "reason": "cost"},
                    "debug_logs": {"keep_days": 30}}))
