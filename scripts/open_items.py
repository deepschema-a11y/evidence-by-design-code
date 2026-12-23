"""open_items.py - open limitations with owners and review dates."""
def overdue(items, today):
    return [i["item"] for i in items if i["review"] < today]

if __name__ == "__main__":
    print(overdue([{"item": "outcome lag", "review": "2028-03-01"},
                   {"item": "vendor notice", "review": "2028-01-10"}], "2028-02-01"))
