"""config_guard.py - live settings must match the released ones."""
def mismatches(released, live):
    keys = set(released) | set(live)
    return sorted((k, released.get(k), live.get(k)) for k in keys if released.get(k) != live.get(k))

if __name__ == "__main__":
    print(mismatches({"threshold": 55, "review_thin": True}, {"threshold": 58, "review_thin": True}))
