"""load_check.py - refuse a model file that is not the approved one."""
import hashlib

def verify(blob, approved):
    digest = hashlib.sha256(blob).hexdigest()
    if digest not in approved:
        raise PermissionError(f"model {digest[:12]} is not approved")
    return digest[:12]

if __name__ == "__main__":
    good = b"weights-v14"
    ok = {hashlib.sha256(good).hexdigest()}
    print(verify(good, ok))
    try:
        verify(b"weights-v14-modified", ok)
    except PermissionError as e:
        print(e)
