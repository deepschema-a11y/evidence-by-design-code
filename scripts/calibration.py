"""calibration.py - predicted and observed default by band."""
def bands(rows, edges=(0.02, 0.05, 0.10, 1.0)):
    out, low = [], 0.0
    for hi in edges:
        g = [r for r in rows if low <= r[0] < hi]
        if g:
            out.append((hi, len(g), round(sum(p for p, _ in g) / len(g), 3),
                        round(sum(y for _, y in g) / len(g), 3)))
        low = hi
    return out

if __name__ == "__main__":
    import random
    random.seed(3)
    rows = [(p, int(random.random() < p * 1.3)) for p in (random.random() * 0.12 for _ in range(20000))]
    for b in bands(rows):
        print(b)
