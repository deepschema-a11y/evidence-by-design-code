"""verify_log.py - check the chain in a JSON lines log."""
import hashlib, json

def verify(lines):
    prev = "0" * 64
    for n, line in enumerate(lines, 1):
        r = json.loads(line)
        want = hashlib.sha256((prev + json.dumps(r["body"], sort_keys=True)).encode()).hexdigest()
        if r["prev"] != prev or r["hash"] != want:
            return f"broken at line {n}"
        prev = r["hash"]
    return "intact"

if __name__ == "__main__":
    body = {"event": "x"}
    h = hashlib.sha256(("0" * 64 + json.dumps(body, sort_keys=True)).encode()).hexdigest()
    print(verify([json.dumps({"body": body, "prev": "0" * 64, "hash": h})]))
