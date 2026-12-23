"""events.py - a catalogue of event types and their owners."""
CATALOGUE = {"decision.scored": "ml", "decision.overridden": "ops", "release.deployed": "platform",
             "config.changed": "platform", "input.rejected": "ml", "system.stopped": "ops",
             "log.accessed": "security"}

def unknown(events):
    return sorted({e["event"] for e in events} - set(CATALOGUE))

def silent(events):
    return sorted(set(CATALOGUE) - {e["event"] for e in events})

if __name__ == "__main__":
    evs = [{"event": "decision.scored"}, {"event": "cache.cleared"}]
    print(unknown(evs), silent(evs)[:3])
