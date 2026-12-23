"""guard.py - reject inputs outside what was tested."""
RANGES = {"age": (18, 85), "income": (400, 30000), "debts": (0, 20000)}

def flags(row):
    out = []
    for k, (lo, hi) in RANGES.items():
        v = row.get(k)
        if v is None:
            out.append(f"{k}_missing")
        elif not lo <= v <= hi:
            out.append(f"{k}_outside_range")
    return out

if __name__ == "__main__":
    print(flags({"age": 90, "income": 2400}))
