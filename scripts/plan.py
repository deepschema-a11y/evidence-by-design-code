"""plan.py - check no task is scheduled before what it needs."""
NEEDS = {"logging": ["classification"], "tests": ["risk_register"], "file": ["tests", "logging"],
         "monitoring": ["logging"]}

def order_errors(weeks):
    return [(t, n) for t, needs in NEEDS.items() for n in needs
            if t in weeks and weeks.get(n, 99) >= weeks[t]]

if __name__ == "__main__":
    print(order_errors({"classification": 1, "logging": 3, "risk_register": 8, "tests": 6,
                        "file": 10, "monitoring": 12}))
