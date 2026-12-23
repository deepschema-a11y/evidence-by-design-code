"""build_file.py - assemble sections, filling values from release data."""
import re

def fill(template, values):
    def sub(m):
        key = m.group(1)
        if key not in values:
            raise KeyError(f"no value for {key}")
        return str(values[key])
    return re.sub(r"\{\{(\w+)\}\}", sub, template)

if __name__ == "__main__":
    print(fill("Release {{release}} has AUC {{auc}} on {{n}} cases.",
               {"release": "rel-7c1a", "auc": 0.781, "n": 41200}))
