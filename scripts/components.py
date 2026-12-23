"""components.py - a component list from a deployment description."""
def components(deploy):
    return [f"{s['name']} {s['image'].split('@')[0]} ({s.get('role', 'unspecified')})"
            for s in deploy["services"]]

if __name__ == "__main__":
    print(components({"services": [
        {"name": "rules", "image": "reg.tessera.example/rules:4.2@sha256:ab", "role": "eligibility"},
        {"name": "scorer", "image": "reg.tessera.example/scorer:14", "role": "model"}]}))
