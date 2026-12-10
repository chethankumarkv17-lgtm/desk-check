# Desk-Check

### Evidence Over Hype

Desk-Check is a Python-based financial research assistant prototype designed to help investors distinguish evidence-backed claims from rumours and potentially misleading information.

It combines citation checking, evidence comparison, source metadata inspection, rumour detection, portfolio risk checks, and experimental forecast evaluation in one Streamlit dashboard.

## Project Features


- **Citation Verification:** Checks whether quoted evidence exists in the associated source text.
- **Data Ingestion:** Loads research documents from JSON files and converts them into searchable chunks with source metadata.
- **Analyst Pipeline:** Processes research claims and associates them with supporting evidence quotes.
- **Rumour Detection:** Uses keyword-based rules to flag potentially suspicious claims.
- **Evidence Intelligence:** Compares research versions and identifies added, removed, unchanged, and modified claims.
- **Source Reliability:** Checks source metadata completeness and connects claims to source chunks.
- **Portfolio Risk Checks:** Includes basic stock allocation and portfolio drawdown limit checks.
- **Forecast Evaluation:** Implemented as a prototype using a demonstration forecast and Brier score evaluation.
- **Market Shock / Evidence Diff:** Implemented as a prototype that compares simulated research claim versions and flags changes for human review.

> > **Important:** Exact quote matching confirms that text is present in a source chunk. It does not prove that the source logically or semantically establishes a claim.

## Forecast Evaluation (Prototype)

The forecast module currently provides a controlled demonstration with:

- Forecast probability: 58%
- Forecast horizon: 4 weeks
- Example claim IDs: TSLA-001, TSLA-002, TSLA-003

A meaningful forecast evaluation requires:

1. A clearly defined event or research claim to predict.
2. A defined forecast horizon.
3. A probability estimate between 0 and 1.
4. A resolved outcome, represented as 1 (yes) or 0 (no).
5. Reliable observations and historical data for meaningful evaluation.

The prototype calculates the Brier score using five predefined test predictions and their binary outcomes in `pipeline/forecast.py`.

The current demonstration produces a Brier score of **0.2505**.

These outcomes are predefined test data, not live market results or a historical forecasting track record. The current forecast is illustrative and is not generated from live market data.

## Market Shock / Evidence Diff (Prototype)

The Market Shock / Evidence Diff module compares two simulated versions of research claims using their unique claim IDs.

It classifies claims into four categories:

- **Added:** A claim appears in the current version but not in the previous version.
- **Removed:** A claim existed in the previous version but is missing from the current version.
- **Unchanged:** The claim text, evidence quote, and source document remain the same.
- **Changed:** One or more tracked fields differ between the two versions.

For modified claims, the system checks three fields:

- Claim text
- Evidence quote
- Source document (`chunk_id`)

### Review Priority

Changed claims receive a review priority based on the number of detected field changes:

- **Medium Priority:** One field has changed.
- **High Priority:** Two or more fields have changed.

Added, removed, and modified claims are marked as **Needs review**.

This severity calculation is a simple review-priority heuristic. It does not establish factual accuracy, financial importance, or actual market impact.

The current implementation uses simulated research data. It is not a live market shock detector or an advanced adversarial misinformation benchmark.

## Source Reliability (Prototype)

The Source Reliability module checks whether research chunks contain identifiable source metadata and whether claims are linked to those chunks.

It currently displays:

- Identified sources
- Total source chunks
- Number of linked claims
- Source names and document types
- Claim linkage for individual source chunks

Source names and document types are currently inferred from text labels in the sample data.

This module checks metadata completeness and claim linkage only. It does not independently authenticate documents, verify original publication URLs, or establish the credibility of external sources.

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

## Technology Stack

- **Python** – Core programming language.
- **Streamlit** – Interactive research dashboard.
- **JSON** – Research data and claim storage.
- **Dataclasses** – Structured representation of research claims.
- **FastAPI and Uvicorn** – Installed dependencies; API integration is not currently implemented.
- **Pydantic** – Installed dependency.
- **python-dotenv** – Environment configuration support.

## AI Model

No external AI or LLM model has been integrated into the current prototype.

Citation verification, analyst processing, portfolio checks, rumour detection, evidence comparison, and forecast evaluation currently use deterministic Python logic and predefined demonstration data.

## AI Development Disclosure

OpenAI ChatGPT was used for coding guidance, debugging assistance, explanations, and project development support.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/chethankumarkv17-lgtm/desk-check.git
```

### 2. Navigate to the project directory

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

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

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

- Citation matching and rejection of invalid evidence.
- Research document ingestion.
- Analyst claim verification.
- Keyword-based rumour detection.
- Portfolio risk checks.
- Evidence comparison and change detection.
- Brier score calculation.
- Source metadata and claim linkage.

## Risk Disclaimer

Desk-Check is an educational and experimental project. It is not a registered investment adviser and does not provide financial advice or recommendations to buy, sell, or hold securities.

Financial markets involve risk. Research outputs and forecasts are not guarantees of returns. Always conduct independent research before making investment decisions.

The project does not provide live market data, automated trading, guaranteed forecasts, or independent verification of every source.

## Project Status

Desk-Check is an active prototype developed for the Promptwaves / Hack2Skill challenge.

Implemented prototype components include:

- Data ingestion and metadata extraction.
- Citation checking and analyst processing.
- Keyword-based rumour detection.
- Evidence Intelligence and simulated claim comparison.
- Source metadata and claim linkage checks.
- Portfolio allocation and drawdown checks.
- Demonstration forecast evaluation using the Brier score.
- Streamlit research dashboard.

Forecast evaluation and Market Shock / Evidence Diff are implemented as prototypes using controlled demonstration data.

Live market data integration, historical forecast validation, independent source authentication, advanced adversarial misinformation testing, and production-grade deployment remain future improvements.

---

**Desk-Check — Evidence Over Hype.**