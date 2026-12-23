"""bootstrap.py - an interval for the difference in a metric."""
import random

def diff_interval(old, new, n=2000, seed=4):
    rnd = random.Random(seed)
    idx = range(len(old))
    diffs = []
    for _ in range(n):
        s = [rnd.choice(idx) for _ in idx]
        diffs.append(sum(new[i] - old[i] for i in s) / len(s))
    diffs.sort()
    return round(diffs[int(n * .025)], 3), round(diffs[int(n * .975)], 3)

if __name__ == "__main__":
    r = random.Random(1)
    old = [int(r.random() < 0.80) for _ in range(500)]
    new = [o if r.random() > 0.05 else 1 for o in old]
    print(diff_interval(old, new))
