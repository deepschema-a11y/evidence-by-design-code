"""auto_promote.py - promote only within the documented bounds."""
def promote(candidate, current, bounds):
    if candidate["features"] != current["features"]:
        return "stop: features changed"
    if candidate["auc"] < bounds["min_auc"] or candidate["gap"] > bounds["max_gap"]:
        return "keep current"
    if abs(candidate["approval_rate"] - current["approval_rate"]) > bounds["max_shift"]:
        return "hold for review"
    return "promote"

if __name__ == "__main__":
    b = {"min_auc": 0.76, "max_gap": 0.10, "max_shift": 0.03}
    cur = {"features": 12, "auc": 0.78, "gap": 0.08, "approval_rate": 0.61}
    print(promote({**cur, "auc": 0.782}, cur, b))
    print(promote({**cur, "approval_rate": 0.67}, cur, b))
    print(promote({**cur, "features": 13}, cur, b))
