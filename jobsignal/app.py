import streamlit as st 
from uuid import uuid4
from agent import check_message


st.title("JobSignal")
st.write("JobSignal is an AI-powered job scam detection assistant that analyzes recruitment messages and identifies potential warning signs using evidence, without making definitive judgments about their legitimacy.")



text = st.text_area("Job message", height=100)

if st.button("Check message"):
    if not text.strip():
        st.warning("Please paste a message first.")
    else:
        with st.spinner("Checking..."):
            report = check_message(text, str(uuid4()))
        if report["error"]:
            st.error(report["answer"])
        else:
            st.subheader("Report")
            st.markdown(report["answer"])
            details = report["details"]
            if details:
                st.subheader("Details found")
                st.json(details)
            tools = ', '.join(report["tools"])
            st.caption("Tools used: " + tools)
  