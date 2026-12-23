"""compare.py - metric changes between releases."""
def delta(old, new, tolerance=0.005):
    return {k: (old[k], new[k]) for k in old if k in new and abs(new[k] - old[k]) > tolerance}

if __name__ == "__main__":
    print(delta({"auc": 0.781, "gbd_gap": 0.08, "flip": 0.02},
                {"auc": 0.783, "gbd_gap": 0.095, "flip": 0.021}))
