"""release_id.py - one identifier from the parts of a release."""
import hashlib, json

def release_id(parts):
    blob = json.dumps(parts, sort_keys=True).encode()
    return "rel-" + hashlib.sha256(blob).hexdigest()[:12]

if __name__ == "__main__":
    p = {"code": "9f1c2ab", "model": "sha256:77aa", "data": "2027-01-05", "config": "v14"}
    print(release_id(p))
    print(release_id({**p, "config": "v15"}))
