"""claims.py - which claims have evidence behind them."""
CLAIMS = {"risk managed": ["risk_register"], "data governed": ["datasheet", "bias_report"],
          "events recorded": ["log_sample", "retention_config"],
          "overseeable": ["override_test"], "accurate": ["eval_report"]}

def unsupported(evidence):
    return {c: [e for e in need if e not in evidence]
            for c, need in CLAIMS.items() if any(e not in evidence for e in need)}

if __name__ == "__main__":
    print(unsupported({"risk_register", "datasheet", "eval_report"}))
