# Desk-Check

### Evidence Over Hype

Desk-Check is a Python-based financial research assistant prototype designed to help Indian retail investors distinguish evidence-backed claims from rumours and potentially misleading information.

## Project Features

- **Citation Verification:** Checks whether quoted evidence exists in the original source.
- **Data Ingestion:** Loads research documents from JSON files and converts them into searchable chunks.
- **Rumour Detection:** Uses keyword-based rules to flag potentially suspicious claims.
- **Analyst Pipeline:** Extracts sentences and associates them with shorter evidence quotes.
- **Portfolio Risk Checks:** Includes basic stock allocation and portfolio drawdown limit checks.
- **Forecast Evaluation:** Planned feature using the Brier score.
- **Market Shock Testing:** Planned adversarial misinformation testing.

> Note: Citation verification currently checks exact quote presence. It does not yet establish whether the source semantically proves a claim.

## Project Architecture

```text
desk-check/
├── app.py
├── pipeline/
│   ├── agents.py
│   ├── citations.py
│   ├── ingest.py
│   ├── portfolio.py
│   └── rumours.py
├── data/
│   └── sample.json
├── outputs/
├── requirements.txt
├── test_agents.py
├── test_citations.py
├── test_ingest.py
├── test_portfolio.py
├── test_rumours.py
├── README.md
└── .gitignore
```

## Technology Stack

- Python
- JSON
- Dataclasses
- Streamlit
- FastAPI and Uvicorn (installed dependencies; API integration is not yet implemented)
- Pydantic
- python-dotenv

## AI Model

No external AI/LLM model has been integrated into the current prototype. Citation verification, analyst processing, portfolio checks, and rumour detection currently use deterministic Python logic.

## AI Development Disclosure

OpenAI ChatGPT was used for coding guidance, debugging assistance, explanations, and project development support.

## Installation

Clone the repository:

```bash
git clone https://github.com/chethankumarkv17-lgtm/desk-check.git
cd desk-check
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it in Git Bash:

```bash
source .venv/Scripts/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## Running Tests

Run the project tests individually:

```bash
python test_citations.py
python test_agents.py
python test_ingest.py
python test_rumours.py
python test_portfolio.py
```

## Risk Disclaimer

Desk-Check is an educational and experimental project. It is not a registered investment adviser and does not provide financial advice or recommendations to buy, sell, or hold securities.

Financial markets involve risk. Research outputs and forecasts are not guarantees of returns. Always conduct independent research before making investment decisions.

## Project Status

This project is under active development for the Promptwaves / Hack2Skill challenge.

Core prototype components include data ingestion, basic citation checking, rule-based rumour detection, an analyst pipeline, a Streamlit interface, and basic portfolio risk checks.

Forecast evaluation, advanced misinformation resistance, and Market Shock testing remain planned improvements.