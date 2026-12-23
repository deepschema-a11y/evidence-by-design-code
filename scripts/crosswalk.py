"""crosswalk.py - one control, many references."""
CONTROLS = {"C-01 release gate": {"ai_act": ["Art 15", "Art 17"], "iso42001": ["lifecycle"]},
            "C-02 decision log": {"ai_act": ["Art 12", "Art 19"], "iso42001": []}}

def covering(framework, ref):
    return [c for c, m in CONTROLS.items() if ref in m.get(framework, [])]

if __name__ == "__main__":
    print(covering("ai_act", "Art 17"), covering("ai_act", "Art 12"))
