"""quality.py - rules applied to every training snapshot."""
RULES = {
    "age_in_range": lambda r: 18 <= r["age"] <= 100,
    "income_present": lambda r: r["income"] is not None,
    "label_binary": lambda r: r["label"] in (0, 1),
}

def check(rows, rules=RULES, max_fail=0.01):
    report = {}
    for name, ok in rules.items():
        bad = sum(1 for r in rows if not ok(r))
        report[name] = (round(bad / len(rows), 3), bad / len(rows) <= max_fail)
    return report

if __name__ == "__main__":
    rows = [{"age": 30, "income": 2400, "label": 0}] * 98
    rows += [{"age": 17, "income": None, "label": 0}] * 2
    print(check(rows))
