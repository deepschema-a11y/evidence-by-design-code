"""perf_table.py - a performance table with counts."""
def table(results):
    head = "| Group | Cases | AUC | Good but declined |\n|---|---|---|---|"
    rows = [f"| {g} | {r['n']} | {r['auc']:.3f} | {r['gbd']:.1%} |" for g, r in results.items()]
    return "\n".join([head] + rows)

if __name__ == "__main__":
    print(table({"all": {"n": 41200, "auc": 0.781, "gbd": 0.118},
                 "thin file": {"n": 1900, "auc": 0.662, "gbd": 0.241}}))
