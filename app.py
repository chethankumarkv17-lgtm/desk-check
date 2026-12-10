
import streamlit as st
from dataclasses import replace

from pipeline.ingest import load_chunks
from pipeline.agents import run_analyst, load_claims
from pipeline.citations import Claim
from pipeline.evidence_diff import compare_claims
from pipeline.rumours import assess_rumour
from pipeline.portfolio import check_allocation, check_drawdown
from pipeline.forecast import get_demo_forecast
from pipeline.source_verification import verify_source_metadata

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Desk-Check",
    page_icon="🔎",
    layout="wide"
)


# ==================================================
# THEME SETTINGS
# ==================================================

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

# Only ONE theme toggle in the entire application
theme_col, empty_col = st.columns([0.16, 0.84])

with theme_col:
    st.toggle(
        "Dark mode",
        key="dark_mode",
        help="Switch between light and dark themes"
    )


# ==================================================
# THEME COLORS
# ==================================================

if st.session_state.dark_mode:

    theme = {
        "background": "#171a18",
        "surface": "#202522",
        "sidebar": "#1c211e",
        "text": "#e8ece8",
        "muted": "#a0aaa2",
        "border": "#39423c",
        "accent": "#8eae94",
        "input": "#252c27",
    }

else:

    theme = {
        "background": "#f4f5f3",
        "surface": "#ffffff",
        "sidebar": "#eceeea",
        "text": "#202522",
        "muted": "#626b64",
        "border": "#d9ddd7",
        "accent": "#526b58",
        "input": "#ffffff",
    }


# ==================================================
# THEME STYLING
# ==================================================

st.markdown(f"""
<style>

:root {{
    --background: {theme["background"]};
    --surface: {theme["surface"]};
    --sidebar: {theme["sidebar"]};
    --text: {theme["text"]};
    --muted: {theme["muted"]};
    --border: {theme["border"]};
    --accent: {theme["accent"]};
    --input: {theme["input"]};
}}

/* Smooth transitions */

.stApp,
[data-testid="stSidebar"],
[data-testid="stMetric"],
[data-testid="stExpander"],
.stTabs [data-baseweb="tab"],
.stTextInput input,
.stTextArea textarea,
.stSelectbox [data-baseweb="select"] {{
    transition:
        background-color 350ms ease,
        color 350ms ease,
        border-color 350ms ease !important;
}}

/* Main background */

.stApp {{
    background-color: var(--background);
    color: var(--text);
}}

.block-container {{
    max-width: 1400px;
    padding-top: 1rem;
    padding-bottom: 3rem;
}}

/* Typography */

h1, h2, h3, h4 {{
    color: var(--text) !important;
    font-weight: 600 !important;
    letter-spacing: -0.4px;
}}

p, label {{
    color: var(--muted);
}}

/* Sidebar */

[data-testid="stSidebar"] {{
    background-color: var(--sidebar);
    border-right: 1px solid var(--border);
}}

/* Theme switch */

[data-testid="stToggle"] {{
    padding: 0 !important;
    margin: 0 !important;
}}

[data-testid="stToggle"] label {{
    font-size: 12px;
    white-space: nowrap;
}}

/* Metrics */

[data-testid="stMetric"] {{
    background-color: var(--surface);
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 16px;
    box-shadow: none;
}}

[data-testid="stMetricValue"] {{
    color: var(--text) !important;
}}

/* Tabs */

.stTabs [data-baseweb="tab-list"] {{
    gap: 20px;
    border-bottom: 1px solid var(--border);
}}

.stTabs [data-baseweb="tab"] {{
    background: transparent;
    color: var(--muted);
    padding: 12px 4px;
    border-radius: 0;
}}

.stTabs [aria-selected="true"] {{
    color: var(--text) !important;
    border-bottom: 2px solid var(--accent);
}}

/* Expanders */

[data-testid="stExpander"] {{
    background-color: var(--surface);
    border: 1px solid var(--border);
    border-radius: 4px;
}}

/* Inputs */

.stTextArea textarea,
.stTextInput input,
.stSelectbox [data-baseweb="select"] {{
    background-color: var(--input);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 3px;
}}

/* Buttons */

.stButton > button {{
    background-color: var(--accent);
    color: #ffffff;
    border: 1px solid var(--accent);
    border-radius: 3px;
    transition: all 250ms ease;
}}

.stButton > button:hover {{
    filter: brightness(0.9);
    color: #ffffff;
}}

/* Dividers */

hr {{
    border-color: var(--border) !important;
}}

/* Alerts */

[data-testid="stAlert"] {{
    border-radius: 3px;
    box-shadow: none;
}}

/* Footer */

footer {{
    visibility: hidden;
}}

</style>
""", unsafe_allow_html=True)


# ==================================================
# LOAD RESEARCH DATA
# ==================================================

@st.cache_data
def get_research_data():

    chunks = load_chunks()

    results = run_analyst(chunks)

    claims = load_claims()

    return chunks, results, claims


chunks, results, claims = get_research_data()

source_report = verify_source_metadata(chunks, claims)

verified = results["verified"]
rejected = results["rejected"]
pass_rate = results["pass_rate"]


# ==================================================
# RESEARCH OVERVIEW
# ==================================================

st.divider()

st.header("📊 Research Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Claims",
    results["total_claims"]
)

col2.metric(
    "Matching Quotes",
    len(verified)
)

col3.metric(
    "Rejected Quotes",
    len(rejected)
)

col4.metric(
    "Quote Match Rate",
    f"{pass_rate * 100:.1f}%"
)

st.caption(
    "Quote matching confirms exact text presence. "
    "It does not prove that a source logically establishes a claim."
)


# ==================================================
# COMPANY OVERVIEW
# ==================================================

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


# ==================================================
# DASHBOARD TABS
# ==================================================

st.divider()
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Citation Checker",
    "Evidence Diff",
    "Rumour Detector",
    "Portfolio Risk",
    "Forecast",
    "Source Reliability"
])


# ==================================================
# TAB 1: CITATION CHECKER
# ==================================================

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


# ==================================================
# # TAB 3: RUMOUR DETECTOR
# ==================================================


# ==================================================
# TAB 2: EVIDENCE INTELLIGENCE
# ==================================================

with tab2:

    st.header("Evidence Intelligence")

    st.write(
        "Understand what changed between two research versions, "
        "which evidence changed, and what needs human review."
    )

    st.caption(
        "Controlled demonstration using simulated claim changes. "
        "This is not a live research feed."
    )

    if len(claims) >= 3:

        # Previous version
        previous_claims = claims[:3]

        # Simulate a modified claim
        changed_claim = replace(
            claims[1],
            text=claims[1].text + " [DEMO CHANGE]",
            quote=claims[1].quote + " [DEMO CHANGE]"
        )

        # Simulate a newly added claim
        added_claim = Claim(
            text="Demonstration claim added in the new version.",
            chunk_id=claims[0].chunk_id,
            quote="Demonstration evidence quote.",
            claim_id="DEMO-ADDED-001"
        )

        # Current version
        current_claims = [
            claims[0],
            changed_claim,
            added_claim
        ]

        diff = compare_claims(
            previous_claims,
            current_claims
        )

        # Summary metrics
        st.divider()
        st.subheader("Change Summary")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Added", len(diff["added"]))
        col2.metric("Unchanged", len(diff["kept"]))
        col3.metric("Removed", len(diff["removed"]))
        col4.metric("Modified", len(diff["changed"]))

        st.divider()

        # Added claims
        with st.expander(
            f"➕ Added Claims ({len(diff['added'])})",
            expanded=True
        ):

            if diff["added"]:

                for item in diff["added"]:

                    claim = item["claim"]

                    st.write("Claim ID:", item["claim_id"])
                    st.write("Claim:", claim.text)
                    st.write("Evidence:", claim.quote)
                    st.caption(item["review_status"])

            else:
                st.caption("No added claims.")

        # Removed claims
        with st.expander(
            f"➖ Removed Claims ({len(diff['removed'])})"
        ):

            if diff["removed"]:

                for item in diff["removed"]:

                    claim = item["claim"]

                    st.write("Claim ID:", item["claim_id"])
                    st.write("Previous claim:", claim.text)
                    st.write("Previous evidence:", claim.quote)
                    st.caption(item["review_status"])

            else:
                st.caption("No removed claims.")

        # Unchanged claims
        with st.expander(
            f"✓ Unchanged Claims ({len(diff['kept'])})"
        ):

            if diff["kept"]:

                for claim in diff["kept"]:

                    st.write("Claim ID:", claim.claim_id)
                    st.write("Claim:", claim.text)

            else:
                st.caption("No unchanged claims.")

        # Modified claims
        with st.expander(
            f"🔍 Modified Claims ({len(diff['changed'])})",
            expanded=True
        ):

            if diff["changed"]:

                for item in diff["changed"]:

                    st.subheader(
                        f"Claim: {item['claim_id']}"
                    )

                    before_col, after_col = st.columns(2)

                    with before_col:

                        st.markdown("**Previous Version**")

                        st.write(item["before"].text)

                        st.markdown("**Previous Evidence**")

                        st.info(item["before"].quote)

                        st.caption(
                            f"Source: {item['before'].chunk_id}"
                        )

                    with after_col:

                        st.markdown("**Current Version**")

                        st.write(item["after"].text)

                        st.markdown("**Current Evidence**")

                        st.info(item["after"].quote)

                        st.caption(
                            f"Source: {item['after'].chunk_id}"
                        )

                    st.markdown("**What changed?**")

                    for change in item["changes"]:
                        st.write("•", change)

                    st.markdown("**Review Priority**")

                    if item["severity"] == "High":
                        st.error("High priority")

                    else:
                        st.warning("Medium priority")

                    st.info(
                        "Human review required: "
                        + item["review_status"]
                    )

                    st.divider()

            else:
                st.success("No modified claims detected.")

        st.caption(
            "Change severity is a review-priority heuristic, "
            "not a measure of factual importance or truth."
        )

    else:

        st.warning(
            "At least three claims are required for this demonstration."
        )


# ==================================================
# TAB 3: RUMOUR DETECTOR
# ==================================================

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

        if not rumour.strip():

            st.info("Please enter a claim before analyzing it.")

        else:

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

    st.caption(
        "This is a keyword-based warning system. "
        "It does not independently determine whether a rumour is true."
    )


# ==================================================
# TAB 4: PORTFOLIO RISK
# ==================================================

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


# ==================================================
# TAB 5: FORECAST AND BRIER SCORE
# ==================================================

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


# ==================================================
# FOOTER AND DISCLAIMER
# ==================================================

st.divider()

st.warning(
    "EDUCATIONAL RESEARCH PROTOTYPE ONLY. "
    "No live market data, automated trading, or guaranteed forecasts. "
    "Exact quote matching does not establish semantic truth. "
    "Rumour detection uses configured warning signs and is not "
    "independent fact verification. Forecasts are illustrative."
)

st.caption("Desk-Check | Evidence Over Hype")

# ==================================================
# TAB 6: SOURCE RELIABILITY
# ==================================================

# ==================================================
# TAB 6: SOURCE RELIABILITY
# ==================================================

with tab6:

    st.header("Source Reliability")

    st.write(
        "Inspect source metadata completeness and "
        "the claims linked to each document."
    )

    st.caption(
        "This module checks metadata and claim linkage. "
        "It does not independently authenticate documents."
    )

    # Group source chunks by document
    source_data = {}

    for chunk_id, item in chunks.items():

        source = item["source"]

        if source not in source_data:

            source_data[source] = {
                "type": item["source_type"],
                "chunks": [],
                "linked_claims": 0,
                "metadata_complete": True
            }

        source_data[source]["chunks"].append(chunk_id)

    # Aggregate verification report
    for chunk_id, item in source_report.items():

        source = item["source"]

        source_data[source]["linked_claims"] += (
            item["linked_claims"]
        )

        if not item["metadata_present"]:
            source_data[source]["metadata_complete"] = False

    # Overview metrics
    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Identified Sources",
        len(source_data)
    )

    col2.metric(
        "Source Chunks",
        len(chunks)
    )

    col3.metric(
        "Linked Claims",
        sum(item["linked_claims"] for item in source_report.values())
    )

    st.divider()

    st.subheader("Source Register")

    for source, details in source_data.items():

        with st.expander(source):

            st.write("Document type:", details["type"])

            st.write(
                "Source chunks:",
                len(details["chunks"])
            )

            st.write(
                "Linked claims:",
                details["linked_claims"]
            )

            if details["metadata_complete"]:

                st.success("Source metadata present")

            else:

                st.error("Missing source metadata")

            st.warning(
                "Authenticity and publication details "
                "have not been independently verified."
            )

            st.caption("Linked source IDs:")

            for chunk_id in details["chunks"]:

                chunk_report = source_report[chunk_id]

                st.write(
                    chunk_id,
                    "—",
                    chunk_report["status"],
                    "—",
                    str(chunk_report["linked_claims"]),
                    "linked claims"
                )


