"""stop.py - a stop switch that fails towards manual review."""
def route(case, switches):
    try:
        stopped = switches["all"] or case["type"] in switches["types"]
    except (KeyError, TypeError):
        stopped = True
    return "manual" if stopped else "scored"

if __name__ == "__main__":
    print(route({"type": "standard"}, {"all": False, "types": ["self_employed"]}),
          route({"type": "self_employed"}, {"all": False, "types": ["self_employed"]}),
          route({"type": "standard"}, None))
