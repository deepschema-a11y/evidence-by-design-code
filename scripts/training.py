"""training.py - who may oversee today."""
import datetime

def authorised(staff, today, valid_days=365):
    return sorted(n for n, last in staff.items()
                  if (today - last).days <= valid_days)

if __name__ == "__main__":
    staff = {"off-17": datetime.date(2027, 3, 1), "off-22": datetime.date(2025, 12, 1)}
    print(authorised(staff, datetime.date(2027, 6, 1)))
