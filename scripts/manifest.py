"""manifest.py - list artefacts in a release folder with checksums."""
import hashlib, json, os, sys

def manifest(folder):
    out = {}
    for root, _, files in os.walk(folder):
        for f in files:
            if f == "manifest.json":
                continue
            p = os.path.join(root, f)
            with open(p, "rb") as fh:
                out[os.path.relpath(p, folder)] = hashlib.sha256(fh.read()).hexdigest()
    return dict(sorted(out.items()))

if __name__ == "__main__":
    print(json.dumps(manifest(sys.argv[1] if len(sys.argv) > 1 else "."), indent=1)[:300])
