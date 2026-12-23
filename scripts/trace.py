"""trace.py - requirement to tests to latest results."""
def matrix(reqs, tests, results):
    out = []
    for r in reqs:
        ts = [t for t, covers in tests.items() if r in covers]
        state = ("no test" if not ts else
                 "pass" if all(results.get(t) for t in ts) else "fail")
        out.append((r, ts, state))
    return out

if __name__ == "__main__":
    for row in matrix(["Art9-R004", "Art12-replay", "Art14-stop"],
                      {"T-02": ["Art9-R004"], "T-21": ["Art12-replay"]},
                      {"T-02": True, "T-21": False}):
        print(row)
