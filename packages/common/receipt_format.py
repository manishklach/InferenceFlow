"""Versioned receipt serialization. Hash integrity is not an operator signature."""
import hashlib
import hmac
import json


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")


def canonical_sha256(value):
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def text_sha256(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def verify_receipt(envelope):
    try:
        return (envelope["receipt"]["schema"] == "inferenceflow.execution-receipt.v1"
                and hmac.compare_digest(canonical_sha256(envelope["receipt"]), envelope["sha256"]))
    except (KeyError, TypeError, ValueError):
        return False
