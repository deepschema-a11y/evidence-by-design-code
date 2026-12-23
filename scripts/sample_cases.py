"""sample_cases.py - a stratified sample for human review."""
import random

def sample(cases, per_stratum, seed=8):
    rnd = random.Random(seed)
    groups = {}
    for c in cases:
        key = ("flagged" if c["flag"] else "near" if abs(c["score"] - 55) <= 3 else "other")
        groups.setdefault(key, []).append(c["id"])
    return {k: sorted(rnd.sample(v, min(per_stratum, len(v)))) for k, v in groups.items()}

if __name__ == "__main__":
    cases = [{"id": i, "score": 30 + i % 50, "flag": i % 41 == 0} for i in range(200)]
    print(sample(cases, 3))
