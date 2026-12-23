"""override_friction.py - steps needed to agree and to disagree."""
def friction(flows):
    a, d = len(flows["agree"]), len(flows["disagree"])
    return {"agree": a, "disagree": d, "biased": d > a + 1}

if __name__ == "__main__":
    print(friction({"agree": ["confirm"],
                    "disagree": ["select override", "pick reason", "write note", "manager approval"]}))
