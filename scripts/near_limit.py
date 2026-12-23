"""near_limit.py - passes that sit close to their limit."""
def near(tests, share=0.85):
    return [t["id"] for t in tests if t["value"] <= t["limit"] and t["value"] >= share * t["limit"]]

if __name__ == "__main__":
    print(near([{"id": "T-03", "value": 0.09, "limit": 0.10},
                {"id": "T-05", "value": 0.01, "limit": 0.03}]))
