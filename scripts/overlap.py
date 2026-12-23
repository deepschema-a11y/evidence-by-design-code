"""overlap.py - people appearing in both sets."""
def overlap(train_ids, test_ids):
    both = set(train_ids) & set(test_ids)
    return len(both), round(len(both) / max(len(set(test_ids)), 1), 3)

if __name__ == "__main__":
    print(overlap(range(0, 1000), range(950, 1200)))
