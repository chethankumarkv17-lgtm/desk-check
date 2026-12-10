
import streamlit as st
from dataclasses import replace

from pipeline.ingest import load_chunks
from pipeline.agents import run_analyst, load_claims
from pipeline.citations import Claim
from pipeline.evidence_diff import compare_claims
from pipeline.rumours import assess_rumour
from pipeline.portfolio import check_allocation, check_drawdown
from pipeline.forecast import get_demo_forecast


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Desk-Check | Evidence Over Hype",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 Desk-Check")
st.subheader("Evidence Over Hype")

st.write(
    "An experimental research assistant that checks "
    "claims against source evidence, tracks evidence changes, "
    "and demonstrates research risk controls."
)

st.caption(
    "Educational prototype | No live trading | No guaranteed forecasts"
)


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def get_research_data():
    chunks = load_chunks()
    results = run_analyst(chunks)
    claims = load_claims()
    return chunks, results, claims


chunks, results, claims = get_research_data()

verified = results["verified"]
rejected = results["rejected"]
pass_rate = results["pass_rate"]


# --------------------------------------------------
# RESEARCH OVERVIEW
# --------------------------------------------------

st.divider()
st.header("📊 Research Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Claims", results["total_claims"])
col2.metric("Verified Quotes", len(verified))
col3.metric("Rejected Quotes", len(rejected))
col4.metric("Quote Match Rate", f"{pass_rate * 100:.1f}%")

st.caption(
    "Quote matching confirms exact text presence. "
    "It does not prove that a source logically establishes a claim."
)


# --------------------------------------------------
# COMPANY OVERVIEW
# --------------------------------------------------

st.divider()
st.header("🏢 Company Research")

company_data = {
    "Tesla": "TSLA",
    "Apple": "AAPL",
    "Microsoft": "MSFT"
}

cols = st.columns(3)

for col, (company, prefix) in zip(cols, company_data.items()):
    company_claims = [
        claim for claim in claims
        if claim.claim_id.startswith(prefix)
    ]

    col.metric(
        company,
        len(company_claims),
        "Research claims"
    )


# --------------------------------------------------
# DASHBOARD TABS
# --------------------------------------------------

st.divider()

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Citation Checker",
    "Evidence Diff",
    "Rumour Detector",
    "Portfolio Risk",
    "Forecast"
])


# --------------------------------------------------
# TAB 1: CITATION CHECKER
# --------------------------------------------------

with tab1:

    st.header("✅ Claims with Matching Evidence")

    for claim in verified:

        with st.expander(claim.text):

            st.write("Claim ID:", claim.claim_id)
            st.write("Source ID:", claim.chunk_id)
            st.write("Evidence quote:", claim.quote)

            st.success(
                "Exact quote found in the selected source."
            )

    st.divider()

    st.header("❌ Rejected Claims")

    if rejected:

        for claim in rejected:

            with st.expander(claim.text):

                st.write("Claim ID:", claim.claim_id)
                st.write("Source ID:", claim.chunk_id)
                st.write("Submitted quote:", claim.quote)

                st.error(
                    "Rejected: The submitted quote was not found "
                    "in the selected source."
                )

    else:
        st.success("No rejected claims found.")


# --------------------------------------------------
# TAB 2: EVIDENCE DIFF
# --------------------------------------------------

with tab2:

    st.header("🔄 Evidence Change Tracker")

    st.write(
        "Controlled demonstration comparing two versions "
        "of a research claim set."
    )

    st.caption(
        "This is a simulated change, not a live judge-feed integration."
    )

    if len(claims) >= 3:

        previous_claims = claims[:3]

        changed_claim = replace(
            claims[1],
            text=claims[1].text + " [DEMO CHANGE]",
            quote=claims[1].quote + " [DEMO CHANGE]"
        )

        added_claim = Claim(
            text="Demonstration claim added in the new version.",
            chunk_id=claims[0].chunk_id,
            quote="Demonstration evidence quote.",
            claim_id="DEMO-ADDED-001"
        )

        current_claims = [
            claims[0],
            changed_claim,
            added_claim
        ]

        diff = compare_claims(
            previous_claims,
            current_claims
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Added", len(diff["added"]))
        col2.metric("Kept", len(diff["kept"]))
        col3.metric("Removed", len(diff["removed"]))
        col4.metric("Changed", len(diff["changed"]))

        with st.expander("➕ Added Claims"):

            for claim in diff["added"]:
                st.write(claim.claim_id, "-", claim.text)

        with st.expander("➖ Removed Claims"):

            for claim in diff["removed"]:
                st.write(claim.claim_id, "-", claim.text)

        with st.expander("🟢 Unchanged Claims"):

            for claim in diff["kept"]:
                st.write(claim.claim_id, "-", claim.text)

        with st.expander("🟠 Changed Claims"):

            for item in diff["changed"]:

                st.write("Claim ID:", item["claim_id"])

                st.write(
                    "Previous:",
                    item["before"].text
                )

                st.write(
                    "Current:",
                    item["after"].text
                )

                st.write(
                    "Previous evidence:",
                    item["before"].quote
                )

                st.write(
                    "Current evidence:",
                    item["after"].quote
                )

    else:
        st.warning(
            "At least three claims are required for this demonstration."
        )


# --------------------------------------------------
# TAB 3: RUMOUR DETECTOR
# --------------------------------------------------

with tab3:

    st.header("🚨 Rumour Warning System")

    rumour = st.text_area(
        "Enter a claim to inspect:",
        placeholder=(
            "Example: Company X is guaranteed profit next month."
        )
    )

    has_evidence = st.checkbox(
        "Supporting evidence is available",
        value=False
    )

    if st.button("Analyze Claim", key="analyze_rumour"):

        warnings = assess_rumour(
            rumour,
            has_evidence
        )

        if warnings:

            st.warning("Warning signs detected.")

            for warning in warnings:
                st.write("⚠️", warning)

        else:
            st.success("No configured warning signs detected.")

        st.info(
            "This is a keyword-based warning system. "
            "It does not independently determine whether a rumour is true."
        )


# --------------------------------------------------
# TAB 4: PORTFOLIO RISK
# --------------------------------------------------

with tab4:

    st.header("🛡️ Portfolio Risk Controls")

    st.write("Maximum single-stock allocation: 25%")

    allocation = st.slider(
        "Single-stock allocation (%)",
        min_value=0,
        max_value=100,
        value=20,
        key="stock_allocation"
    )

    accepted, allocation_message = check_allocation(
        allocation / 100
    )

    if accepted:
        st.success(allocation_message)
    else:
        st.error(allocation_message)

    st.divider()

    st.write("Maximum portfolio drawdown: 10%")

    drawdown = st.slider(
        "Portfolio drawdown (%)",
        min_value=0,
        max_value=100,
        value=5,
        key="portfolio_drawdown"
    )

    within_limit, drawdown_message = check_drawdown(
        drawdown / 100
    )

    if within_limit:
        st.success(drawdown_message)
    else:
        st.warning(drawdown_message)

    st.caption(
        "These are configurable demonstration risk controls, "
        "not brokerage or trading restrictions."
    )


# --------------------------------------------------
# TAB 5: FORECAST AND BRIER SCORE
# --------------------------------------------------

with tab5:

    st.header("📈 Experimental Forecast")

    forecast = get_demo_forecast()

    col1, col2 = st.columns(2)

    col1.metric(
        "Demo Probability",
        f'{forecast["probability"] * 100:.1f}%'
    )

    col2.metric(
        "Forecast Horizon",
        forecast["horizon"]
    )

    st.divider()

    st.subheader("Supporting Claim IDs")

    for claim_id in forecast["claim_ids"]:
        st.code(claim_id)

    st.divider()

    st.subheader("Forecast Evaluation")

    st.metric(
        "Brier Score",
        f'{forecast["brier_score"]:.4f}'
    )

    st.caption(
        "Lower Brier scores indicate better probabilistic accuracy. "
        "This score uses illustrative test outcomes, not real market results."
    )

    with st.expander("View test outcomes"):

        for index, prediction in enumerate(
            forecast["predictions"],
            start=1
        ):

            st.write(
                f"Test {index}: "
                f'Probability = {prediction["probability"]:.2f}, '
                f'Outcome = {prediction["outcome"]}'
            )


# --------------------------------------------------
# FOOTER AND DISCLAIMER
# --------------------------------------------------

st.divider()

st.warning(
    "EDUCATIONAL RESEARCH PROTOTYPE ONLY. "
    "No live market data, automated trading, or guaranteed forecasts. "
    "Exact quote matching does not establish semantic truth. "
    "Rumour detection uses configured warning signs and is not "
    "independent fact verification. Forecasts are illustrative."
)

st.caption("Desk-Check | Evidence Over Hype")
