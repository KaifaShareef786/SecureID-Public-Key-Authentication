import streamlit as st, pandas as pd, plotly.express as px
from database import audit_rows
st.title('Security Analytics'); st.caption('Analytics based on synthetic simulator activity.')
events=[e for e in audit_rows(5000) if e['event']=='AUTHENTICATION']
if not events: st.info('Run authentication or negative tests to populate analytics.')
else:
    df=pd.DataFrame(events); c1,c2=st.columns(2)
    with c1:
        counts=df.groupby('outcome').size().reset_index(name='Events')
        st.plotly_chart(px.pie(counts,names='outcome',values='Events',hole=.52,title='Verification outcome distribution'),use_container_width=True)
    with c2:
        df['Time']=pd.to_datetime(df['timestamp'],errors='coerce').dt.floor('min')
        trend=df.groupby(['Time','outcome']).size().reset_index(name='Events')
        st.plotly_chart(px.line(trend,x='Time',y='Events',color='outcome',markers=True,title='Authentication event trend'),use_container_width=True)
    st.metric('Authentication events',len(events))
