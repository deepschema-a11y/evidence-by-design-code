"""tool_gate.py - enforce permissions on each tool call."""
def allowed(perms, tool, approval=None):
    p = perms.get(tool)
    if p is None or p["approval"] == "never_automated":
        return False
    return p["approval"] == "none" or approval == p["approval"]

if __name__ == "__main__":
    p = {"read_application": {"approval": "none"}, "draft_decision": {"approval": "officer"},
         "send_decision": {"approval": "never_automated"}}
    for t, a in (("read_application", None), ("draft_decision", None),
                 ("draft_decision", "officer"), ("send_decision", "officer"), ("delete", None)):
        print(t, allowed(p, t, a))
