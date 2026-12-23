"""claims_scan.py - marketing phrases outside the intended purpose."""
EXCLUDED = ["mortgage", "business loan", "employment", "fully automated", "guarantee"]

def scan(text):
    return [p for p in EXCLUDED if p in text.lower()]

if __name__ == "__main__":
    print(scan("Fully automated decisions for every mortgage and consumer loan."))
