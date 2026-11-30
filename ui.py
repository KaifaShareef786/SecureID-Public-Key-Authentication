"""Shared visual styling for the SecureID Streamlit application."""
import streamlit as st
def theme():
    st.markdown("""<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Space+Grotesk:wght@500;700&display=swap');
    html,body,[class*='css']{font-family:'DM Sans',sans-serif}.stApp{background:#f3f6fb}
    [data-testid='stSidebar']{background:linear-gradient(180deg,#0a1225,#102844)}[data-testid='stSidebar'] *{color:#edf5ff!important}
    .sid-banner{padding:30px;border-radius:22px;color:white;background:linear-gradient(110deg,#0d1830,#174b6a,#087c85);margin-bottom:18px;box-shadow:0 16px 34px #12304420}
    .sid-banner h1{font-family:'Space Grotesk',sans-serif;color:#fff;font-size:2.2rem;margin:8px 0}.sid-banner p{color:#dcebf8;margin:0}.sid-banner small{letter-spacing:3px;font-weight:700;color:#b8d8e8}
    div[data-testid='stMetric']{background:white;border:1px solid #dfe8f1;border-radius:16px;padding:14px}h1,h2,h3{color:#132541}
    </style>""", unsafe_allow_html=True)
def banner(kicker,title,sub):
    st.markdown(f'<div class="sid-banner"><small>{kicker}</small><h1>{title}</h1><p>{sub}</p></div>',unsafe_allow_html=True)
