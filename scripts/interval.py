"""interval.py - a Wilson interval for a rate."""
from math import sqrt

def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return round(c - h, 3), round(c + h, 3)

if __name__ == "__main__":
    print(wilson(7, 20), wilson(350, 1000))
