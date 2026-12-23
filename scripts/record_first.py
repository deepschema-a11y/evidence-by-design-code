"""record_first.py - no decision without a record."""
def decide(score_fn, write, case):
    score = score_fn(case)
    try:
        write({"case": case["id"], "score": score})
    except OSError:
        return {"route": "manual", "reason": "log unavailable"}
    return {"route": "scored", "score": score}

if __name__ == "__main__":
    def broken(e):
        raise OSError("disk full")
    print(decide(lambda c: 61, broken, {"id": "app-1"}))
    print(decide(lambda c: 61, lambda e: None, {"id": "app-1"}))
