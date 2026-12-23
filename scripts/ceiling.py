"""ceiling.py - the upper limit for a tier."""
TIERS = {"prohibited": (35e6, .07), "obligations": (15e6, .03), "information": (7.5e6, .01)}

def ceiling(tier, turnover, smaller_firm=False):
    fixed, share = TIERS[tier]
    pick = min if smaller_firm else max
    return pick(fixed, share * turnover)

if __name__ == "__main__":
    print(ceiling("obligations", 2e9), ceiling("obligations", 40e6, smaller_firm=True))
