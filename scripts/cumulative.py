"""cumulative.py - total movement since the assessed release."""
def moved(history, limit=0.05):
    total = round(history[-1] - history[0], 3)
    return total, abs(total) > limit

if __name__ == "__main__":
    print(moved([0.61, 0.62, 0.63, 0.64, 0.65, 0.67]))
