"""genlog.py - a record for one generated text."""
import hashlib

def record(template_id, model, params, context_refs, output, edited_by_user):
    return {"template": template_id, "model": model, "params": params,
            "context": context_refs,
            "output_hash": hashlib.sha256(output.encode()).hexdigest()[:16],
            "edited": edited_by_user}

if __name__ == "__main__":
    print(record("explain-v3", "assistant-2027-01", {"temperature": 0},
                 ["doc:payslip-9"], "Your income supports...", True))
