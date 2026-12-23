"""deployer_pack.py - what a deployer should receive."""
PACK = ["instructions", "performance_by_group", "log_guide", "oversight_guide",
        "incident_contact", "change_notice_terms"]

def missing(files):
    return [p for p in PACK if not any(f.startswith(p) for f in files)]

if __name__ == "__main__":
    print(missing(["instructions-v3.pdf", "log_guide.md"]))
