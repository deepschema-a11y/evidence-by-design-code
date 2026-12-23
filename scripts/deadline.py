"""deadline.py - latest report date from the day of awareness."""
import datetime
DAYS = {"general": 15, "death": 10, "widespread": 2, "infrastructure": 2}

def due(aware, kinds):
    return aware + datetime.timedelta(days=min(DAYS[k] for k in kinds))

if __name__ == "__main__":
    d = datetime.date(2028, 3, 6)
    print(due(d, ["general"]), due(d, ["general", "widespread"]))
