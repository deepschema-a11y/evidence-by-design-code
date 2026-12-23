"""declaration.py - fields a declaration needs before signing."""
FIELDS = ["system_name", "release", "provider", "address", "sole_responsibility",
          "conforms_to", "standards", "place", "date", "signatory"]

def unfilled(decl):
    return [f for f in FIELDS if not decl.get(f)]

if __name__ == "__main__":
    print(unfilled({"system_name": "Tessera Affordability", "release": "rel-7c1a",
                    "provider": "Tessera Credit"}))
