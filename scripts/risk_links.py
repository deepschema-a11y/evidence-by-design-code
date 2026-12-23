"""risk_links.py - every measure has tests that exist and pass."""
def check(register, results):
    problems = []
    for r in register:
        if not r.get("tests"):
            problems.append((r["id"], "no test"))
        for t in r.get("tests", []):
            if t not in results:
                problems.append((r["id"], f"{t} missing"))
            elif not results[t]:
                problems.append((r["id"], f"{t} failing"))
    return problems

if __name__ == "__main__":
    reg = [{"id": "R-004", "tests": ["test_thin_file_parity", "test_thin_file_routed"]},
           {"id": "R-009", "tests": []}]
    print(check(reg, {"test_thin_file_parity": False}))
