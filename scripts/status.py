"""status.py - readiness by requirement area."""
def readiness(areas):
    return {a: f"{sum(v.values())}/{len(v)}" for a, v in areas.items()}

def next_actions(areas):
    return [f"{a}: {item}" for a, v in areas.items() for item, done in v.items() if not done]

if __name__ == "__main__":
    s = {"logging": {"schema": True, "retention": True, "replay drill": False},
         "oversight": {"override": True, "stop drill": False}}
    print(readiness(s))
    print(next_actions(s))
