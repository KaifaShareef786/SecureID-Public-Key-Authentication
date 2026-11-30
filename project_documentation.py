import streamlit as st
st.title('Project Documentation')
st.markdown('''### Artifact 6 — Public-Key Authentication & Identity Verification
**Purpose:** demonstrate proof of possession of an enrolled private key without transmitting it.

**Technical design**
- RSA 2048 demonstration key pair
- RSA-PSS signatures with SHA-256
- Fresh random challenge, identity/context binding
- Verification and challenge-freshness concept
- Key revocation state and audit trail

**Core modules:** `crypto_engine.py` (crypto primitives), `auth_engine.py` (flow), `database.py` (SQLite persistence), `ui.py` (shared styling), `pages/` (feature screens).

**Limitations:** classroom simulator only. It has not been security-audited. Private-key storage in the SQLite demo database is simplified and not suitable for production.
''')
