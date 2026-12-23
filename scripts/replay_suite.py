"""replay_suite.py - stored cases must reproduce exactly."""
def check(cases, model, tolerance=0):
    return [c["id"] for c in cases if abs(model(c["inputs"]) - c["expected"]) > tolerance]

if __name__ == "__main__":
    cases = [{"id": 1, "inputs": {"x": 10}, "expected": 20}, {"id": 2, "inputs": {"x": 7}, "expected": 15}]
    print(check(cases, lambda i: i["x"] * 2))
