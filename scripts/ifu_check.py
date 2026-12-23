"""ifu_check.py - headings the instructions must have."""
NEEDED = ["provider", "intended purpose", "performance", "limitations", "input data",
          "interpreting output", "human oversight", "logs", "maintenance", "lifetime"]

def missing(text):
    heads = [l.lstrip("# ").lower() for l in text.splitlines() if l.startswith("#")]
    return [n for n in NEEDED if not any(n in h for h in heads)]

if __name__ == "__main__":
    print(missing("# Provider\n## Intended purpose\n## Performance\n## Logs"))
