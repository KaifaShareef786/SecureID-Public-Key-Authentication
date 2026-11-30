import streamlit as st
from database import users
from auth_engine import authenticate
st.title('Authentication Center'); st.caption('Run challenge–response with an active demo identity.')
active=[u['name'] for u in users() if u['status']=='ACTIVE']
if not active: st.info('Register an identity first in Identity Registry.')
else:
    identity=st.selectbox('Active identity',active)
    st.markdown('**Flow:** fresh nonce → signed challenge → RSA-PSS verification → audit record')
    if st.button('Authenticate',type='primary'):
        ok,msg=authenticate(identity); st.success(msg) if ok else st.error(msg)
