"""perturb.py - how often small input changes flip the decision."""
import random

def flip_rate(model, rows, threshold, jitter=0.01, trials=20, seed=1):
    rnd = random.Random(seed)
    flips = total = 0
    for r in rows:
        base = model(r) >= threshold
        for _ in range(trials):
            n = {k: v * (1 + rnd.uniform(-jitter, jitter)) for k, v in r.items()}
            flips += (model(n) >= threshold) != base
            total += 1
    return round(flips / total, 3)

if __name__ == "__main__":
    model = lambda r: (r["income"] - r["debts"]) / 40
    rows = [{"income": 2400 + i * 10, "debts": 200} for i in range(40)]
    print(flip_rate(model, rows, 55))
