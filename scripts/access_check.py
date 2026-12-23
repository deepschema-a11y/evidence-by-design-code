"""access_check.py - grants that break the rules."""
def violations(access):
    out = []
    for store, a in access.items():
        if set(a["delete"]) - {"retention_job"}:
            out.append((store, "human delete"))
        if set(a["write"]) - {"service", "pipeline"}:
            out.append((store, "human write"))
    return out

if __name__ == "__main__":
    print(violations({"events": {"write": ["service"], "delete": ["ml"]}}))
