import streamlit as st
from database import users, register, revoke
st.title('Identity Registry'); st.caption('Synthetic account enrollment, public-key registry, and key status management.')
name=st.text_input('Demo identity name',placeholder='Example: Student-01')
if st.button('Register identity',type='primary'):
    ok,msg=register(name); st.success(msg) if ok else st.warning(msg)
rows=users()
if rows:
    st.dataframe([{'Identity':r['name'],'Status':r['status'],'Created':r['created_at']} for r in rows],hide_index=True,use_container_width=True)
    active=[r['name'] for r in rows if r['status']=='ACTIVE']
    if active:
        target=st.selectbox('Select identity to revoke',active)
        if st.button('Revoke selected key'): revoke(target); st.warning('Identity revoked. Refresh to view status.')
    with st.expander('Public-key viewer'):
        chosen=st.selectbox('Identity',[r['name'] for r in rows],key='keyview')
        st.code(next(r['public_key'] for r in rows if r['name']==chosen),language='text')
else: st.info('Register a fictional identity to get started.')
