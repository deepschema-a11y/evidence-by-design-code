"""standards.py - which requirements have a method on record."""
def gaps(requirements, register):
    return [r for r in requirements if r not in register or not register[r].get("method")]

if __name__ == "__main__":
    reg = {"Art 17": {"method": "EN 18286:2026"}, "Art 12": {"method": "internal logging spec v3"},
           "Art 9": {}}
    print(gaps(["Art 9", "Art 10", "Art 12", "Art 17"], reg))
