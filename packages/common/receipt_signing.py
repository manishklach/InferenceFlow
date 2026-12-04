"""Ed25519 signatures over domain-separated, canonical execution receipts."""
import base64
import hashlib
from functools import lru_cache
from pathlib import Path

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey

from packages.common.receipt_format import canonical_bytes, verify_receipt


def key_id(public_key):
    raw = public_key.public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    return hashlib.sha256(raw).hexdigest()


@lru_cache(maxsize=1)
def load_signer(path):
    key = serialization.load_pem_private_key(Path(path).read_bytes(), password=None)
    if not isinstance(key, Ed25519PrivateKey):
        raise ValueError("Receipt signing requires an Ed25519 private key")
    return key


def signing_input(receipt, kid):
    return b"InferenceFlow/receipt-signature/v1\0" + canonical_bytes(
        {"alg": "Ed25519", "kid": kid, "receipt": receipt}
    )


def sign_receipt(receipt, signer):
    kid = key_id(signer.public_key())
    signature = signer.sign(signing_input(receipt, kid))
    return {"alg": "Ed25519", "kid": kid, "value": base64.b64encode(signature).decode("ascii")}


def verify_signed_receipt(envelope, trusted_public_keys):
    """Require a valid operator signature from a caller-trusted set of public PEMs."""
    try:
        if not verify_receipt(envelope) or envelope["receipt"]["attestation"] != "operator_record_signed":
            return False
        signature = envelope["signature"]
        if signature["alg"] != "Ed25519":
            return False
        for pem in trusted_public_keys:
            key = serialization.load_pem_public_key(pem)
            if isinstance(key, Ed25519PublicKey) and key_id(key) == signature["kid"]:
                key.verify(base64.b64decode(signature["value"], validate=True),
                           signing_input(envelope["receipt"], signature["kid"]))
                return True
    except (InvalidSignature, KeyError, TypeError, ValueError):
        return False
    return False
