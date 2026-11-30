"""RSA key generation, signing, and signature verification primitives."""
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization

def make_keypair():
    private = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    priv = private.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
    pub = private.public_key().public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo)
    return priv, pub

def sign(priv_pem: bytes, payload: bytes) -> bytes:
    key = serialization.load_pem_private_key(priv_pem, password=None)
    return key.sign(payload, padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH), hashes.SHA256())

def verify(pub_pem: bytes, payload: bytes, signature: bytes) -> bool:
    key = serialization.load_pem_public_key(pub_pem)
    try:
        key.verify(signature, payload, padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH), hashes.SHA256())
        return True
    except Exception:
        return False
