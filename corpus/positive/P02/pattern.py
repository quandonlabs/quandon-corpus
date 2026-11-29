# corpus/positive/P02/pattern.py
import hashlib
 
def legacy_digest(data: bytes) -> str:
    return hashlib.sha1(data).hexdigest()
