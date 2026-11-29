# corpus/negative/N01/pattern.py
import hashlib
 
# Historically this used md5; replaced in 2024.
def content_hash(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()