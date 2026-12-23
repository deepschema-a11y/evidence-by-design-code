"""psi.py - population stability index between two samples."""
from math import log

def psi(expected, actual, edges):
    def share(xs):
        counts = [0] * (len(edges) + 1)
        for x in xs:
            counts[sum(x > e for e in edges)] += 1
        return [max(c / len(xs), 1e-4) for c in counts]
    return round(sum((a - e) * log(a / e) for e, a in zip(share(expected), share(actual))), 3)

if __name__ == "__main__":
    import random
    random.seed(2)
    base = [random.gauss(2500, 600) for _ in range(5000)]
    now = [random.gauss(2900, 700) for _ in range(5000)]
    print(psi(base, base, [1800, 2300, 2800, 3300]), psi(base, now, [1800, 2300, 2800, 3300]))
