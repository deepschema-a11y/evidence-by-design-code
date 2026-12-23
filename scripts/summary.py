"""summary.py - a one page release summary."""
def summary(rel):
    lines = [f"# Release {rel['id']}", ""]
    lines.append(f"Tests: {rel['passed']} of {rel['total']} passed")
    lines.append(f"Open risks rated high: {len(rel['high_risks'])}")
    lines.append(f"Change class: {rel['change_class']}")
    lines.append("Accepted exceptions: " + (", ".join(rel["exceptions"]) or "none"))
    lines.append("Approved by: " + ", ".join(rel["approvers"]))
    return "\n".join(lines)

if __name__ == "__main__":
    print(summary({"id": "rel-7c1a", "passed": 41, "total": 42, "high_risks": [],
                   "change_class": "within bounds", "exceptions": ["T-09 signed by jonas"],
                   "approvers": ["ines", "jonas"]}))
