"""capacity.py - days of backlog if all cases go manual."""
def backlog(cases_per_day, officers, minutes_each, minutes_per_officer=360):
    can = officers * minutes_per_officer / minutes_each
    return {"manual_capacity": int(can), "backlog_per_day": max(0, int(cases_per_day - can))}

if __name__ == "__main__":
    print(backlog(900, 14, 12))
