import streamlit as st, pandas as pd
from database import audit_rows
st.title('Audit Logs'); st.caption('Review event history and export CSV for coursework analysis.')
rows=audit_rows(1000)
if rows:
    df=pd.DataFrame(rows); st.dataframe(df,hide_index=True,use_container_width=True)
    st.download_button('Export audit log (CSV)',df.to_csv(index=False).encode(),file_name='secureid_audit.csv',mime='text/csv')
else: st.info('No audit events yet.')
