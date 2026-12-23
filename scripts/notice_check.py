"""notice_check.py - changes announced too late."""
import datetime

def late(changes, days=30):
    return [c["id"] for c in changes if (c["effective"] - c["announced"]).days < days]

if __name__ == "__main__":
    d = datetime.date
    print(late([{"id": "rel-1", "announced": d(2028, 1, 2), "effective": d(2028, 2, 5)},
                {"id": "rel-2", "announced": d(2028, 3, 1), "effective": d(2028, 3, 8)}]))
