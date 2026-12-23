"""release_checks.py - the procedure for release, as code."""
def blockers(rel):
    checks = {
        "tests passed": rel.get("tests_passed"),
        "risk review dated": rel.get("risk_review"),
        "docs built": rel.get("docs_hash"),
        "two approvers": len(set(rel.get("approvers", []))) >= 2,
        "change classified": rel.get("change_class") == "within bounds",
    }
    return [name for name, ok in checks.items() if not ok]

if __name__ == "__main__":
    print(blockers({"tests_passed": True, "risk_review": "2027-03-01",
                    "approvers": ["ines", "ines"], "change_class": "within bounds"}))
