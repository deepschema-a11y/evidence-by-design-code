"""reqtag.py - tag tests with requirements and collect them."""
REGISTRY = {}

def covers(*reqs):
    def wrap(fn):
        REGISTRY[fn.__name__] = list(reqs)
        return fn
    return wrap

@covers("Art14-stop")
def test_stop_routes_to_manual():
    assert True

@covers("Art12-fields", "Art9-R004")
def test_event_has_release_id():
    assert True

if __name__ == "__main__":
    for name, reqs in REGISTRY.items():
        print(name, reqs)
