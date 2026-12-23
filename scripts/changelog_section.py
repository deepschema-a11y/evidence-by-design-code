"""changelog_section.py - release entries from a list of releases."""
def section(releases):
    lines = ["| Release | Date | Class | Approved by | Summary |", "|---|---|---|---|---|"]
    for r in sorted(releases, key=lambda r: r["date"], reverse=True):
        lines.append(f"| {r['id']} | {r['date']} | {r['class']} | {', '.join(r['by'])} | {r['summary']} |")
    return "\n".join(lines)

if __name__ == "__main__":
    print(section([{"id": "rel-7c1a", "date": "2027-03-01", "class": "within bounds",
                    "by": ["ines", "jonas"], "summary": "monthly retrain"}]))
