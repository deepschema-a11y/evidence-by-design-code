"""export.py - a bundle for one request with an index."""
def index(items):
    lines = ["# Evidence index", ""]
    for n, i in enumerate(sorted(items, key=lambda i: i["article"]), 1):
        lines.append(f"{n}. Article {i['article']}: {i['title']} (file {i['file']}, sha256 {i['sha'][:8]})")
    return "\n".join(lines)

if __name__ == "__main__":
    print(index([{"article": 12, "title": "Decision log extract", "file": "log.jsonl", "sha": "ab" * 32},
                 {"article": 9, "title": "Risk register", "file": "risk.pdf", "sha": "cd" * 32}]))
