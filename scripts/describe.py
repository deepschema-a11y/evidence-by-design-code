"""describe.py - a description block from the system card."""
def describe(card):
    return "\n".join(f"{k.replace('_', ' ').capitalize()}: "
                     f"{', '.join(v) if isinstance(v, list) else v}" for k, v in card.items())

if __name__ == "__main__":
    print(describe({"name": "tessera-affordability", "release": "rel-7c1a",
                    "markets": ["NL", "DE"], "used_by": "loan officers"}))
