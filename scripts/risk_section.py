"""risk_section.py - the risk register as a readable section."""
def section(register):
    out = ["## Risk management", ""]
    for r in sorted(register, key=lambda r: ("high", "medium", "low").index(r["residual"])):
        out += [f"### {r['id']}: {r['harm']}",
                f"Measures: {'; '.join(r['measures'])}.",
                f"Verified by: {', '.join(r['tests'])}.",
                f"Residual risk: {r['residual']}. Owner: {r['owner']}. Reviewed {r['reviewed']}.", ""]
    return "\n".join(out)

if __name__ == "__main__":
    print(section([{"id": "R-004", "harm": "thin files declined too often", "residual": "medium",
                    "measures": ["route to review"], "tests": ["T-02"], "owner": "ines",
                    "reviewed": "2027-02-03"}]))
