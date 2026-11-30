import streamlit as st
st.set_page_config(page_title="SecureID | Identity Lab", page_icon="🔐", layout="wide")
from database import initialize, metrics
from ui import theme, banner
initialize()
theme()
banner("ARTIFACT 06", "Public-Key Authentication & Identity Verification", "Challenge–Response Security • Digital Signatures • Identity Proof")
with st.container(border=True):
    st.markdown("### Project Team")
    st.markdown("**Kaifa Shareef** — BSM-23-26  \n**Hadisa Mariyum** — BSM-23-18  \n**Kainat Aslam** — BSM-23-36")
    st.caption("BS Mathematics · Semester VII · Introduction to Cryptography")
m=metrics()
for col,(label,value) in zip(st.columns(4), [('Registered identities',m['users']),('Auth. attempts',m['attempts']),('Verified',m['verified']),('Rejected',m['rejected'])]): col.metric(label,value)
st.markdown("### Authentication workflow")
left,right=st.columns(2)
with left:
    st.markdown("1. Register a fictional identity and public key.\n2. Generate a fresh challenge.\n3. Sign the challenge.\n4. Verify signature, expiry, and key status.\n5. Consume challenge and record audit event.")
with right:
    st.markdown("### Security controls modeled")
    st.markdown("RSA-PSS/SHA-256 signatures • challenge freshness • negative tests • revocation • audit logs")
st.info("Use sidebar pages: Identity Registry, Authentication Center, Verification Lab, Security Analytics, Audit Logs.")
st.warning("Educational simulator with synthetic identities. Not production authentication or real-world identity proofing.")
