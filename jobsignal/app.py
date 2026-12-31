
import streamlit as st
from uuid import uuid4
from agent import check_message
from triage import read_inbox, suggest
from mover import move_to_quarantine



st.title("JobSignal")

st.write(
    "An AI-powered job scam detection assistant that "
    "identifies potential warning signs using evidence."
)

tab1, tab2 = st.tabs(["Check a message", "Inbox Triage"])

with tab1:

    if "thread_id" not in st.session_state:
        st.session_state["thread_id"] = str(uuid4())

    if "history" not in st.session_state:
        st.session_state["history"] = []

    if st.button("New conversation"):
        st.session_state["thread_id"] = str(uuid4())
        st.session_state["history"] = []

    for message in st.session_state["history"]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    text = st.chat_input(
        "Paste a job message or ask a follow-up",
        key="chat_input"
    )

    if text:
        st.session_state["history"].append({
            "role": "user",
            "content": text
        })

        with st.chat_message("user"):
            st.markdown(text)

        with st.chat_message("assistant"):
            with st.spinner("Investigating..."):
                report = check_message(
                    text,
                    st.session_state["thread_id"]
                )

            if report["error"]:
                st.error(report["answer"])

            else:
                st.markdown(report["answer"])

                if report["details"]:
                    with st.expander("Details found"):
                        st.json(report["details"])

                if report["tools"]:
                    st.caption(
                        "Tools used: " + ", ".join(report["tools"])
                    )

        st.session_state["history"].append({
            "role": "assistant",
            "content": report["answer"]
        })


with tab2:
    st.subheader("Inbox Triage")
    st.write("Investigate recruitment messages from your inbox.")

    inbox = read_inbox()

    st.write(f"Messages found: {len(inbox)}")

    if "inbox_results" not in st.session_state:
        st.session_state["inbox_results"] = {}

    if "move_notice" in st.session_state:
        st.success(st.session_state.pop("move_notice"))

    if not inbox:
        st.info("Your inbox is empty.")

    if st.button("Scan Inbox", disabled=not inbox):

        st.session_state["inbox_results"] = {}

        with st.spinner("Investigating inbox messages..."):

            for msg in inbox:

                report = check_message(
                    msg["text"],
                    str(uuid4())
                )

                action = suggest(report)

                st.session_state["inbox_results"][msg["file"]] = {
                    "report": report,
                    "action": action,
                    "text": msg["text"]
                }

    for msg in inbox:

        with st.expander(msg["file"]):

            st.write(msg["text"])

            result = st.session_state["inbox_results"].get(
                msg["file"]
            )

            if result and result.get("text") == msg["text"]:

                action = result["action"]

                if action == "quarantine":
                    st.error("Suggested action: Quarantine")

                elif action == "keep":
                    st.success("Suggested action: Keep")

                else:
                    st.warning("Suggested action: Review")

                st.markdown(result["report"]["answer"])

                if action == "quarantine":

                    if st.button(
                        "Move to quarantine",
                        key=f"move_{msg['file']}"
                    ):

                        moved = move_to_quarantine(msg["file"])

                        if moved is not None:

                            st.session_state["inbox_results"].pop(
                                msg["file"], None
                            )

                            st.session_state["move_notice"] = (
                                f"{msg['file']} moved to quarantine."
                            )

                            st.rerun()

                        else:
                            st.error("Unable to move the file.")
