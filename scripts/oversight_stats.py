"""oversight_stats.py - signs that review is a rubber stamp."""
def stats(reviews, fast_seconds=20):
    n = len(reviews)
    agree = sum(r["decision"] == r["suggestion"] for r in reviews)
    fast = sum(r["seconds"] < fast_seconds for r in reviews)
    return {"n": n, "agreement": round(agree / n, 3), "fast": round(fast / n, 3),
            "warn": agree / n > 0.98 and fast / n > 0.3}

if __name__ == "__main__":
    rs = [{"decision": "decline", "suggestion": "decline", "seconds": 9}] * 99
    rs += [{"decision": "approve", "suggestion": "decline", "seconds": 300}]
    print(stats(rs))
