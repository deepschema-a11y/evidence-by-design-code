"""countdown.py - working weeks left before an application date."""
import datetime

def weeks(today, due, holidays_per_year=6):
    total = (due - today).days / 7
    return round(total - holidays_per_year * total / 52)

if __name__ == "__main__":
    print(weeks(datetime.date(2027, 1, 4), datetime.date(2027, 12, 2)))
