"""filled.py - share of technical file sections with content."""
def empty(sections, min_words=50):
    return [k for k, v in sections.items() if len(v.split()) < min_words]

if __name__ == "__main__":
    print(empty({"1 description": "word " * 120, "5 risk": "to do", "9 monitoring": ""}))
