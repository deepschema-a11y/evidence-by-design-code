"""textcheck.py - required and forbidden content in generated explanations."""
import re

def check(text, must, never):
    return {"missing": [m for m in must if not re.search(m, text, re.I)],
            "forbidden": [n for n in never if re.search(n, text, re.I)]}

if __name__ == "__main__":
    t = "Your declared income and existing debts were the main factors. You will surely be approved."
    print(check(t, ["income", "debts", "review"], ["surely", "nationality", "guarantee"]))
