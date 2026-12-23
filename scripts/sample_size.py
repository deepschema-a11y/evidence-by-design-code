"""sample_size.py - cases needed to estimate a rate within a margin."""
from math import ceil

def needed(rate, margin, z=1.96):
    return ceil(z * z * rate * (1 - rate) / margin ** 2)

if __name__ == "__main__":
    for margin in (0.05, 0.02, 0.01):
        print(margin, needed(0.12, margin))
