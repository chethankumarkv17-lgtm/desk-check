# Desk-Check

### Evidence Over Hype

Desk-Check is an educational financial research prototype built using Python and Streamlit.

It demonstrates how predefined financial research claims can be checked against source text, how simulated evidence changes can be reviewed, and how simple warning and portfolio risk rules can be presented through an interactive dashboard.

**Important:** Desk-Check is a deterministic research prototype, not an autonomous AI research system.

## Project Features

- **Citation Verification:** Checks whether a manually supplied evidence quote exists in its selected source text.
- **Data Ingestion:** Loads predefined JSON research documents and converts their content into source chunks.
- **Analyst Pipeline:** Loads manually authored research claims and checks their associated evidence quotes.
- **Rumour Detection:** Uses configured keyword rules and an evidence-availability checkbox to flag potential warning signs.
- **Evidence Intelligence:** Compares simulated research claim versions and identifies added, unchanged, removed, and modified claims.
- **Source Reliability:** Checks source metadata completeness and connects claims to their associated source chunks.
- **Portfolio Risk Controls:** Checks manually supplied stock allocation and drawdown values against configurable thresholds.
- **Forecast Demonstration:** Displays a fixed example probability and calculates a Brier score using predefined test outcomes.

## Implementation Details and Limitations

### 1. No LLM Agents or Analyst Debate

The current project does not implement three autonomous research analysts, an analyst debate process, or a judge agent.

No external LLM or AI model is integrated.

The `pipeline/agents.py` module is a deterministic Python helper. It loads predefined claims from JSON and checks their associated evidence quotes.

### 2. Claims Are Manually Written

Research claims and their associated evidence quotes are manually authored in:

`claims/claims.json`

The application does not automatically extract claims from original research documents.

The claim text, evidence quote, and source chunk ID are provided before verification.

### 3. Citation Verification

The Citation Checker determines whether a submitted evidence quote exists in the selected source chunk.

A matching quote confirms exact text presence only. It does not prove:

- That the entire claim is logically supported.
- That the claim is factually correct.
- That the source document is authentic.
- That the interpretation of the evidence is accurate.

The fabricated-quote test demonstrates rejection when the submitted quote does not exist in the selected source.

This is not a general-purpose fact-checking or prompt-injection defense system.

### 4. Rumour Detection

The Rumour Detector uses configured keyword matching.

Examples of configured warning phrases include:

- Unconfirmed
- Rumour / rumor
- Allegedly
- Reportedly
- Might happen
- Could happen
- Guaranteed profit
- Sure shot
- 100% return
- Secret tip

The module also checks whether the user indicates that supporting evidence is available.

It may miss suspicious claims using different wording and may flag harmless text containing configured phrases.

It does not independently determine whether a rumour is true or false.

### 5. Evidence Intelligence / Evidence Diff

The Evidence Intelligence module compares two simulated versions of research claims using unique claim IDs.

It identifies:

- **Added:** A claim exists in the current version but not the previous version.
- **Unchanged:** The tracked claim fields remain the same.
- **Removed:** A previous claim is missing from the current version.
- **Modified:** One or more tracked fields have changed.

Tracked fields include claim text, evidence quote, and source document reference.

Modified claims receive a review priority:

- **Medium:** One field has changed.
- **High:** Two or more fields have changed.

These priorities are simple review heuristics. They do not measure factual importance or actual financial impact.

The current implementation uses simulated research data. It is not a live Market Shock detector, social rumour corroboration system, or instruction-injection detector.

### 6. Forecast Demonstration

The current Forecast module displays:

- Demonstration probability: 58%
- Forecast horizon: 4 weeks
- Example claim IDs: TSLA-001, TSLA-002, TSLA-003

The probability is fixed in `pipeline/forecast.py`. It is not generated from live market information.

The Brier score is calculated using five predefined probability and binary-outcome pairs.

The current demonstration produces a Brier score of **0.2505**.

These are illustrative test outcomes, not actual market observations or a historical forecasting track record.

The score is displayed in the Forecast tab. This demonstration does not establish predictive accuracy or investment performance.

### 7. Portfolio Risk Controls

The portfolio module checks two manually supplied values:

- Single-stock allocation against a 25% threshold.
- Portfolio drawdown percentage against a 10% threshold.

The application rejects an allocation above 25% and displays a warning when the supplied drawdown exceeds 10%.

It does not connect to a real portfolio, import holdings, calculate drawdown from historical portfolio prices, or calculate a Sharpe ratio.

These are demonstration risk thresholds, not brokerage or trading restrictions.

### 8. Source Reliability

The Source Reliability module checks source metadata completeness and claim-to-source-chunk relationships.

It displays:

- Identified sources.
- Source chunks.
- Linked claims.
- Source names and document types.
- Individual claim-to-source relationships.

Source labels and document types are inferred from text labels in the sample data.

It does not independently authenticate documents, verify publication URLs, or calculate the credibility of external sources.

## Technology Stack

- Python
- Streamlit
- JSON
- Dataclasses
- FastAPI and Uvicorn (installed dependencies; API integration is not implemented)
- Pydantic
- python-dotenv

## AI Model and Development Disclosure

No external AI or LLM model is integrated into the current application.

The research claim processing, citation checking, rumour detection, evidence comparison, portfolio checks, and forecast demonstration use deterministic Python logic and predefined data.

OpenAI ChatGPT was used for coding guidance, debugging assistance, explanations, and project development support.

## Project Architecture

```text
desk-check/
│
├── app.py
│
├── pipeline/
│   ├── agents.py
│   ├── citations.py
│   ├── ingest.py
│   ├── portfolio.py
│   ├── rumours.py
│   ├── evidence_diff.py
│   ├── forecast.py
│   └── source_verification.py
│
├── claims/
│   └── claims.json
│
├── data/
│   └── sample.json
│
├── outputs/
│
├── requirements.txt
├── README.md
├── .gitignore
│
├── test_agents.py
├── test_citations.py
├── test_ingest.py
├── test_portfolio.py
├── test_rumours.py
├── test_evidence_diff.py
├── test_forecast.py
└── test_source_verification.py
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/chethankumarkv17-lgtm/desk-check.git
```

### 2. Navigate to the project

```bash
cd desk-check
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Git Bash on Windows:

```bash
source .venv/Scripts/activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Running the Application

```bash
python -m streamlit run app.py
```

Open the local address displayed in your terminal, usually:

```text
http://localhost:8501
```

## Running Tests

The project includes eight standalone test scripts.

Run them individually:

```bash
python test_citations.py
python test_ingest.py
python test_agents.py
python test_rumours.py
python test_portfolio.py
python test_evidence_diff.py
python test_forecast.py
python test_source_verification.py
```

The tests cover:

- Exact quote matching and rejection.
- Research document ingestion.
- Predefined claim processing.
- Keyword-based rumour warnings.
- Portfolio threshold checks.
- Simulated evidence comparisons.
- Brier score calculation.
- Source metadata and claim linkage.

## Risk Disclaimer

Desk-Check is an educational and experimental project. It is not a registered investment adviser and does not provide financial advice or recommendations to buy, sell, or hold securities.

The application does not provide live market data, automated trading, guaranteed forecasts, or independent authentication of every source.

Financial markets involve risk. Always conduct independent research before making investment decisions.

## Project Status

Desk-Check is a working educational research prototype developed for the Promptwaves / Hack2Skill challenge.

The current implementation includes:

- A six-tab Streamlit dashboard.
- Sample JSON research documents.
- Manually authored claims and evidence quotes.
- Exact quote matching.
- Deterministic analyst processing.
- Keyword-based rumour warnings.
- Simulated Evidence Intelligence comparisons.
- Source metadata and claim linkage checks.
- Basic portfolio allocation and drawdown thresholds.
- An illustrative forecast and Brier score calculation.

Three-agent research analysis, AI-generated claim extraction, live source authentication, real portfolio analytics, live Market Shock detection, and market-validated forecasting are not implemented.

Future development would require real document extraction, independent analysis, reliable external data, and validation against real-world outcomes.

---

**Desk-Check — Evidence Over Hype.**