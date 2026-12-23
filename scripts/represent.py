"""represent.py - groups under-represented against a reference."""
def under(data_counts, reference_share, ratio=0.8):
    total = sum(data_counts.values())
    return {g: (round(data_counts.get(g, 0) / total, 3), s)
            for g, s in reference_share.items() if data_counts.get(g, 0) / total < s * ratio}

if __name__ == "__main__":
    print(under({"18-25": 2000, "26-45": 60000, "46+": 38000},
                {"18-25": 0.11, "26-45": 0.50, "46+": 0.39}))
