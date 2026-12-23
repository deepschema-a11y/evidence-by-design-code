"""factor_check.py - do the named factors actually move the score."""
def check(score, case, factors, improve):
    base = score(case)
    out = {}
    for f in factors:
        changed = dict(case, **{f: improve[f](case[f])})
        out[f] = score(changed) - base
    return out

if __name__ == "__main__":
    s = lambda c: c["income"] // 50 - c["debts"] // 25
    print(check(s, {"income": 2400, "debts": 500, "age": 30}, ["debts", "age"],
                {"debts": lambda v: v - 200, "age": lambda v: v + 5}))
