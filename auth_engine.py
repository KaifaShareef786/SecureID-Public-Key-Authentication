"""Challenge authentication and safe negative-test simulation."""
import secrets, time
from crypto_engine import sign, verify
from database import get_user, record
TTL_SECONDS=60

def challenge_message(identity, nonce): return f"SecureID|AUTH|{identity}|{nonce}".encode()
def authenticate(identity):
    user=get_user(identity)
    if not user or user['status']!='ACTIVE':
        record(identity,'AUTHENTICATION','REJECTED','Unknown or revoked identity'); return False,'Unknown or revoked identity.'
    nonce=secrets.token_urlsafe(32); issued=time.monotonic(); payload=challenge_message(identity,nonce)
    signature=sign(user['private_key'].encode(),payload)
    if time.monotonic()-issued>TTL_SECONDS:
        record(identity,'AUTHENTICATION','REJECTED','Challenge expired'); return False,'Challenge expired.'
    accepted=verify(user['public_key'].encode(),payload,signature)
    record(identity,'AUTHENTICATION','VERIFIED' if accepted else 'REJECTED','Challenge signature verified' if accepted else 'Signature check failed')
    return accepted,'Signature accepted — challenge verified.' if accepted else 'Signature rejected.'
def negative_test(identity,case):
    user=get_user(identity)
    if not user: record(identity,'AUTHENTICATION','REJECTED','Verification lab: identity not found'); return False,'Identity not found.'
    nonce=secrets.token_urlsafe(32); payload=challenge_message(identity,nonce); signature=sign(user['private_key'].encode(),payload)
    if case=='Altered message': payload+=b'|tampered'
    else: signature=signature[:-1]+bytes([signature[-1]^1])
    accepted=verify(user['public_key'].encode(),payload,signature)
    record(identity,'AUTHENTICATION','VERIFIED' if accepted else 'REJECTED',f'Verification lab: {case}')
    return accepted,'Test accepted unexpectedly.' if accepted else f'Expected rejection confirmed: {case}.'
