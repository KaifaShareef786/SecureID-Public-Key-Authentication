import streamlit as st
from database import users
from auth_engine import negative_test
st.title('Verification Lab'); st.caption('Controlled negative tests: altered message or signature should be rejected.')
identities=[u['name'] for u in users()]
if not identities: st.info('Register an identity first.')
else:
    identity=st.selectbox('Identity',identities)
    case=st.radio('Test scenario',['Altered message','Altered signature'],horizontal=True)
    if st.button('Run negative test'):
        ok,msg=negative_test(identity,case); st.error(msg) if ok else st.success(msg)
