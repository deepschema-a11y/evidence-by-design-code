"""gate.py - evaluate results against the committed plan."""
import json

def gate(plan, results, release):
    rows = []
    for t in plan:
        v = results.get(t["metric"])
        if v is None:
            ok = False
        elif "minimum" in t:
            ok = v >= t["minimum"]
        else:
            ok = v <= t["maximum"]
        rows.append({"id": t["id"], "value": v, "passed": ok})
    return {"release": release, "passed": all(r["passed"] for r in rows), "tests": rows}

if __name__ == "__main__":
    plan = [{"id": "T-01", "metric": "auc", "minimum": 0.76},
            {"id": "T-03", "metric": "gbd_gap", "maximum": 0.10},
            {"id": "T-05", "metric": "flip_rate", "maximum": 0.03}]
    print(json.dumps(gate(plan, {"auc": 0.781, "gbd_gap": 0.12}, "rel-7c1a")))
