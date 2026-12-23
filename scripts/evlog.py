"""evlog.py - one writer for typed, chained events."""
import datetime, hashlib, json, os

SCHEMA = {"decision.scored": {"application_ref", "input_hash", "score", "threshold"},
          "config.changed": {"key", "old", "new", "by", "reason"},
          "system.stopped": {"by", "scope", "reason"}}

class EventLog:
    def __init__(self, path, release_id):
        if not release_id:
            raise ValueError("release_id is required")
        self.path, self.release_id, self.prev = path, release_id, "0" * 64
        if os.path.exists(path):
            with open(path) as f:
                for line in f:
                    self.prev = json.loads(line)["hash"]

    def write(self, event, **fields):
        missing = SCHEMA[event] - set(fields)
        if missing:
            raise ValueError(f"{event} missing {sorted(missing)}")
        body = {"event": event, "release_id": self.release_id,
                "time_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), **fields}
        digest = hashlib.sha256((self.prev + json.dumps(body, sort_keys=True)).encode()).hexdigest()
        with open(self.path, "a") as f:
            f.write(json.dumps({"body": body, "prev": self.prev, "hash": digest}) + "\n")
            f.flush()
            os.fsync(f.fileno())
        self.prev = digest
        return digest

if __name__ == "__main__":
    import tempfile
    p = os.path.join(tempfile.mkdtemp(), "events.jsonl")
    log = EventLog(p, "rel-7c1a")
    log.write("config.changed", key="threshold", old=55, new=57, by="jonas", reason="D-012")
    EventLog(p, "rel-7c1a").write("system.stopped", by="ines", scope="self_employed", reason="drill")
    print(sum(1 for _ in open(p)))
    try:
        log.write("decision.scored", score=61)
    except ValueError as e:
        print(e)
