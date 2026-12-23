"""affected.py - which customers run an affected release."""
def affected(deployments, bad_releases):
    return sorted({d["customer"] for d in deployments if d["release"] in bad_releases})

if __name__ == "__main__":
    ds = [{"customer": "bank-a", "release": "rel-7c1a"}, {"customer": "bank-b", "release": "rel-90ff"}]
    print(affected(ds, {"rel-7c1a"}))
