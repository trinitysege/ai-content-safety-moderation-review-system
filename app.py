import streamlit as st
import pandas as pd
from pathlib import Path
from moderation import flag_content

st.set_page_config(page_title="Content Safety Review", layout="wide")
st.title("AI Content Safety and Moderation Review System")
st.caption("Portfolio simulation • Policy flags • Severity triage • Human moderation")

data = pd.read_csv(Path(__file__).parent / "data" / "moderation_queue.csv").fillna("")
if "decisions" not in st.session_state:
    st.session_state.decisions = {}

st.sidebar.header("Moderation queue")
item_id = st.sidebar.selectbox("Select content item", data.item_id.tolist())
row = data[data.item_id == item_id].iloc[0].to_dict()
automated = flag_content(row["content"])
st.subheader(f"Content item: {item_id}")
st.write(row["content"])
st.caption(f"Source: {row['source']} • Language: {row['language']}")

a,b,c = st.columns(3)
a.metric("Automated flag", "Flagged" if automated["flagged"] else "No flag")
b.metric("Suggested category", automated["category"])
c.metric("Suggested severity", automated["severity"])
if automated["flagged"]:
    st.warning("Automated screening detected a possible policy concern. This is a triage signal, not a final decision.")
else:
    st.success("No configured keyword trigger found. Human review is still required.")

st.markdown("### Human moderator decision")
with st.form("moderation_form"):
    decision = st.selectbox("Final decision", ["Allow", "Remove", "Escalate", "Needs context"])
    category = st.selectbox("Policy category", ["None", "Harassment", "Threat", "Hate or demeaning content", "Self-harm concern", "Spam or scam", "Sexual content", "Other"])
    severity = st.selectbox("Severity", ["None", "Low", "Medium", "High", "Critical"])
    rationale = st.text_area("Reviewer rationale (required)")
    submit = st.form_submit_button("Save moderation decision")
if submit:
    if not rationale.strip():
        st.error("A rationale is required for auditability.")
    else:
        st.session_state.decisions[item_id] = {
            "item_id":item_id, "automated_flag":automated["flagged"],
            "suggested_category":automated["category"], "decision":decision,
            "review_category":category, "severity":severity, "rationale":rationale.strip()
        }
        st.success("Decision saved.")

st.markdown("### Moderation audit")
st.metric("Reviewed items", f"{len(st.session_state.decisions)} / {len(data)}")
if st.session_state.decisions:
    out = pd.DataFrame(st.session_state.decisions.values())
    st.dataframe(out, use_container_width=True)
    st.download_button("Export moderation decisions", out.to_csv(index=False), "moderation_decisions.csv", "text/csv")
