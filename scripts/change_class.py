"""change_class.py - classify a release against agreed bounds."""
def classify(change, metrics, bounds):
    a = bounds["allowed_without_reassessment"]
    if change.get("new_features") or change.get("new_market") or change.get("new_family"):
        return "reassess"
    if metrics["auc"] < a["min_auc_overall"] or metrics["auc_thin"] < a["min_auc_thin_file"]:
        return "block"
    return "within bounds" if metrics["gbd_gap"] <= a["max_gbd_gap"] else "block"

if __name__ == "__main__":
    b = {"allowed_without_reassessment": {"min_auc_overall": 0.76, "min_auc_thin_file": 0.65,
                                          "max_gbd_gap": 0.10}}
    print(classify({}, {"auc": 0.78, "auc_thin": 0.66, "gbd_gap": 0.08}, b))
    print(classify({"new_market": "FR"}, {"auc": 0.78, "auc_thin": 0.66, "gbd_gap": 0.08}, b))
