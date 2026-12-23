"""event.py - build and validate a decision event."""
import datetime, hashlib, json, uuid

REQUIRED = ["event_id", "time_utc", "release_id", "application_ref", "input_ref",
            "input_hash", "score", "factors", "threshold", "flags", "caller"]

def make(release, app_ref, inputs, score, factors, threshold, caller, flags=()):
    blob = json.dumps(inputs, sort_keys=True).encode()
    digest = hashlib.sha256(blob).hexdigest()
    e = {"event_id": str(uuid.uuid4()),
         "time_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
         "release_id": release, "application_ref": app_ref,
         "input_ref": f"inputs/{digest[:2]}/{digest}", "input_hash": digest,
         "score": score, "factors": factors, "threshold": threshold,
         "flags": list(flags), "caller": caller}
    missing = [k for k in REQUIRED if e.get(k) is None]
    if missing:
        raise ValueError(f"missing {missing}")
    return e

if __name__ == "__main__":
    e = make("rel-7c1a", "app-5521", {"income": 2400, "debts": 300}, 62,
             ["income", "debts", "history"], 55, "origination-api")
    print(e["input_hash"][:12], e["score"], e["flags"])
