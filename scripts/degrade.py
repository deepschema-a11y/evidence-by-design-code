"""degrade.py - behaviour when a dependency is unavailable."""
POLICY = {"features": "manual", "model": "manual", "eventlog": "manual", "explainer": "template"}

def behaviour(down):
    actions = {POLICY[d] for d in down}
    return "manual" if "manual" in actions else ("template" if actions else "normal")

if __name__ == "__main__":
    for d in ([], ["explainer"], ["explainer", "eventlog"]):
        print(d, behaviour(d))
