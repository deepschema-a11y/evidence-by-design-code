"""domain.py - is the input inside the tested operating domain."""
def inside(sample, domain):
    return [k for k, (lo, hi) in domain.items() if not lo <= sample[k] <= hi]

if __name__ == "__main__":
    print(inside({"lux": 12, "speed": 0.8}, {"lux": (50, 100000), "speed": (0, 1.5)}))
