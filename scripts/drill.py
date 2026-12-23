"""drill.py - choose random evidence requests for a rehearsal."""
import random

REQUESTS = ["reconstruct a decision", "show a failed test and its outcome",
            "show risk review for the last release", "show an override and its reason",
            "show retention lock settings", "show deployer instructions version",
            "show monitoring alert and closure"]

def draw(n=3, seed=None):
    return random.Random(seed).sample(REQUESTS, n)

if __name__ == "__main__":
    for r in draw(seed=11):
        print(r)
