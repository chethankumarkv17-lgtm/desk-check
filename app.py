
import streamlit as st

from pipeline.ingest import load_chunks
from pipeline.agents import run_analyst

st.set_page_config(
    page_title="Desk-Check",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 Desk-Check")
st.subheader("Evidence Over Hype")

st.write(
    "An experimental research assistant that checks "
    "claims against their source evidence."
)

# Load source documents
chunks = load_chunks()

# Run analyst
results = run_analyst(chunks)

verified = results["verified"]
rejected = results["rejected"]
pass_rate = results["pass_rate"]

# Dashboard metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Claims", results["total_claims"])
col2.metric("Verified Claims", len(verified))
col3.metric("Rejected Claims", len(rejected))

st.divider()

st.subheader("Citation Verification")

st.metric("Pass Rate", f"{pass_rate * 100:.1f}%")

st.subheader("✅ Verified Claims")

for claim in verified:
    with st.expander(claim.text):
        st.write("Source ID:", claim.chunk_id)
        st.write("Evidence:", claim.quote)

st.subheader("❌ Rejected Claims")

if rejected:
    for claim in rejected:
        st.write(claim.text)
else:
    st.success("No rejected claims found.")

st.divider()

st.warning(
    "Educational prototype only. "
    "Not investment advice. "
    "No returns are guaranteed."
)
