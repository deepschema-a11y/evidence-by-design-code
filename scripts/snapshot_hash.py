"""snapshot_hash.py - a stable hash of rows, order independent."""
import hashlib

def snapshot_hash(rows):
    digests = sorted(hashlib.sha256("|".join(map(str, r)).encode()).digest() for r in rows)
    return hashlib.sha256(b"".join(digests)).hexdigest()[:16]

if __name__ == "__main__":
    a = [(1, 30, 0), (2, 45, 1)]
    print(snapshot_hash(a), snapshot_hash(list(reversed(a))))
