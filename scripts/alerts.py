"""alerts.py - alerts past their response time."""
def overdue(alerts, now):
    limit = {"high": 1, "medium": 5, "low": 20}
    return [a["id"] for a in alerts
            if not a.get("closed") and now - a["day"] > limit[a["level"]]]

if __name__ == "__main__":
    a = [{"id": "A1", "level": "high", "day": 10}, {"id": "A2", "level": "low", "day": 1},
         {"id": "A3", "level": "medium", "day": 2, "closed": True}]
    print(overdue(a, 14))
