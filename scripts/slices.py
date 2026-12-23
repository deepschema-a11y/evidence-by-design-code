"""slices.py - metric by group, with small groups flagged."""
def auc(pairs):
    pos = [s for s, y in pairs if y]
    neg = [s for s, y in pairs if not y]
    if not pos or not neg:
        return None
    wins = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return round(wins / (len(pos) * len(neg)), 3)

def by_group(rows, min_n=100):
    groups = {}
    for g, s, y in rows:
        groups.setdefault(g, []).append((s, y))
    return {g: {"n": len(p), "auc": auc(p), "small": len(p) < min_n} for g, p in groups.items()}

if __name__ == "__main__":
    import random
    random.seed(5)
    rows = []
    for g, n, noise in (("full", 600, 0.15), ("thin", 60, 0.6)):
        for _ in range(n):
            y = int(random.random() < 0.3)
            rows.append((g, y * 0.5 + random.gauss(0, noise), y))
    print(by_group(rows))
