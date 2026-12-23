"""replay.py - rerun a decision and compare."""
import hashlib, json

def replay(event, store, models):
    inputs = store[event["input_ref"]]
    if hashlib.sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest() != event["input_hash"]:
        return "inputs changed"
    again = models[event["release_id"]](inputs)
    return "reproduced" if again == event["score"] else f"differs: {again} vs {event['score']}"

if __name__ == "__main__":
    inp = {"income": 2400, "debts": 300}
    h = hashlib.sha256(json.dumps(inp, sort_keys=True).encode()).hexdigest()
    ev = {"input_ref": "i1", "input_hash": h, "release_id": "rel-a", "score": 62}
    models = {"rel-a": lambda x: int((x["income"] - x["debts"]) / 34), "rel-b": lambda x: 50}
    print(replay(ev, {"i1": inp}, models))
    print(replay({**ev, "release_id": "rel-b"}, {"i1": inp}, models))
