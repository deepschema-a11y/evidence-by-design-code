"""inventory.py - systems without a current classification."""
def unclassified(systems):
    return [s["name"] for s in systems if not s.get("classification") or s.get("changed_since")]

if __name__ == "__main__":
    print(unclassified([{"name": "drafter", "classification": "minimal"},
                        {"name": "router"},
                        {"name": "ranker", "classification": "minimal", "changed_since": True}]))
