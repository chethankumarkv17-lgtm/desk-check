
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
col2.metric("Quote Matches", len(verified))
col3.metric("Rejected Claims", len(rejected))

st.divider()

st.subheader("📊 Evidence Matching Results")

st.metric("Quote Match Rate", f"{pass_rate * 100:.2f}%")

st.caption(
    "This percentage measures exact evidence-quote matches. "
    "It does not establish that a source logically proves a claim."
)

# Verified claims
st.subheader("✅ Claims with Matching Evidence")

for claim in verified:
    with st.expander(claim.text):
        st.write("Source ID:", claim.chunk_id)
        st.write("Evidence quote:", claim.quote)
        st.success("Exact quote found in the selected source.")

# Rejected claims
st.subheader("❌ Rejected Claims")

if rejected:
    for claim in rejected:
        with st.expander(claim.text):
            st.write("Source ID:", claim.chunk_id)
            st.write("Submitted quote:", claim.quote)
            st.error(
                "Rejected: The submitted quote was not found "
                "in the selected source."
            )
else:
    st.success("No rejected claims found.")

st.divider()

st.warning(
    "Educational prototype only. "
    "This tool checks exact quote presence, not semantic truth. "
    "It is not investment advice. No returns are guaranteed."
)
