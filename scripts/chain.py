"""chain.py - a hash chain over log records."""
import hashlib, json

def add(chain, record):
    prev = chain[-1]["hash"] if chain else "0" * 64
    body = json.dumps(record, sort_keys=True)
    chain.append({"record": record, "prev": prev,
                  "hash": hashlib.sha256((prev + body).encode()).hexdigest()})
    return chain

def verify(chain):
    prev = "0" * 64
    for i, c in enumerate(chain):
        want = hashlib.sha256((prev + json.dumps(c["record"], sort_keys=True)).encode()).hexdigest()
        if c["prev"] != prev or c["hash"] != want:
            return i
        prev = c["hash"]
    return None

if __name__ == "__main__":
    ch = []
    for s in (62, 41, 77):
        add(ch, {"score": s})
    print(verify(ch))
    ch[1]["record"]["score"] = 80
    print(verify(ch))
