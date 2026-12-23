"""validate.py - required keys in each compliance file."""
REQUIRED = {"system-card": ["name", "purpose", "owner", "markets"],
            "risk": ["id", "harm", "measures", "tests", "residual", "owner", "reviewed"],
            "monitor": ["signal", "source", "every", "alert", "owner"]}

def errors(kind, items):
    items = items if isinstance(items, list) else [items]
    return [(i, k) for i, item in enumerate(items) for k in REQUIRED[kind] if not item.get(k)]

if __name__ == "__main__":
    print(errors("monitor", [{"signal": "drift", "source": "events", "every": "day", "owner": "ml"}]))
