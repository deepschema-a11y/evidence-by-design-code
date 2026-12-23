"""stale.py - risk entries not reviewed within a year."""
import datetime

def stale(register, today, days=365):
    return [r["id"] for r in register
            if (today - datetime.date.fromisoformat(r["reviewed"])).days > days]

if __name__ == "__main__":
    print(stale([{"id": "R-1", "reviewed": "2026-11-02"}, {"id": "R-2", "reviewed": "2027-12-02"}],
                datetime.date(2028, 1, 15)))
