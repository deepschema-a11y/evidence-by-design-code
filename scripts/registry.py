"""registry.py - only one model in service, none deleted while needed."""
def problems(models, needed_versions):
    live = [m for m in models if m["status"] == "in service"]
    have = {m["version"] for m in models if m["status"] != "deleted"}
    out = [] if len(live) == 1 else [f"{len(live)} in service"]
    return out + [f"version {v} needed but gone" for v in sorted(needed_versions - have)]

if __name__ == "__main__":
    ms = [{"version": 13, "status": "deleted"}, {"version": 14, "status": "in service"}]
    print(problems(ms, {13, 14}))
