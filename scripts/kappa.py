"""kappa.py - agreement between two reviewers beyond chance."""
def kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(k) / n) * (b.count(k) / n) for k in set(a) | set(b))
    return round((po - pe) / (1 - pe), 2) if pe < 1 else 1.0

if __name__ == "__main__":
    a = ["ok"] * 40 + ["wrong"] * 10
    b = ["ok"] * 37 + ["wrong"] * 3 + ["wrong"] * 8 + ["ok"] * 2
    print(kappa(a, b))
