"""freeze.py - copy evidence and record checksums."""
import hashlib, os, shutil, json

def freeze(paths, dest):
    os.makedirs(dest, exist_ok=True)
    sums = {}
    for p in paths:
        q = shutil.copy2(p, dest)
        with open(q, "rb") as f:
            sums[os.path.basename(q)] = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(dest, "checksums.json"), "w") as f:
        json.dump(sums, f)
    return sorted(sums)

if __name__ == "__main__":
    import tempfile
    d = tempfile.mkdtemp()
    p = os.path.join(d, "events.log")
    open(p, "w").write("decision.scored app-1\n")
    print(freeze([p], os.path.join(d, "incident-001")))
