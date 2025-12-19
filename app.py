import streamlit as st
from utils import compute_match

st.title("AI Resume Screener")

resume = st.text_area("Paste Resume Text")
jd = st.text_area("Paste Job Description")

if st.button("Analyze"):
    if resume and jd:
        score, missing = compute_match(resume, jd)
        st.metric("Match Score", f"{score}%")
        st.write("Missing Skills:")
        st.write(missing)
    else:
        st.warning("Please provide both inputs.")
