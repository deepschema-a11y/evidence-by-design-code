"""flag_review.py - flags that were acted on without review."""
def unreviewed(flags):
    return [f["id"] for f in flags if f["action"] != "none" and not f.get("reviewer")]

if __name__ == "__main__":
    print(unreviewed([{"id": "F1", "action": "void_exam"}, {"id": "F2", "action": "none"},
                      {"id": "F3", "action": "void_exam", "reviewer": "t-4"}]))
