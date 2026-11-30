SecureID — Public-Key Authentication & Identity Verification
Streamlit educational website for Artifact 6. Demonstrates RSA-PSS challenge-response verification, fictional identity registration, negative tests, key revocation, SQLite audit logs, and analytics.
Group members
Kaifa Shareef — BSM-23-26
Hadisa Mariyum — BSM-23-18
Kainat Aslam — BSM-23-36
Files
app.py: landing page and overview
crypto_engine.py: RSA key generation, signing, verification
auth_engine.py: challenge-response authentication and negative testing
database.py: SQLite identity and audit data
ui.py: shared theme/banner
pages/: registry, authentication, verification, analytics, audit, documentation screens
Run locally
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
Deploy on Streamlit Community Cloud using app.py as the entry file. Warning: classroom prototype, fictional identities only. Demo database stores private key in simplified form; never use real keys/accounts.
