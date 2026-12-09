# Desk-Check

### Evidence Over Hype

Desk-Check is a Python-based financial research assistant prototype designed to help Indian retail investors distinguish evidence-backed claims from rumours and misleading information.

## Project Features

- **Citation Verification:** Checks whether a claim's quoted evidence exists in the original source.
- **Data Ingestion:** Loads research documents from JSON files and converts them into searchable chunks.
- **Rumour Detection:** Prototype keyword-based detection of potentially suspicious claims.
- **Forecast Evaluation:** Planned feature using the Brier score.
- **Portfolio Risk Management:** Planned feature for position limits and drawdown controls.
- **Market Shock Testing:** Planned adversarial misinformation testing.

## Project Architecture

```text
desk-check/
├── app.py
├── pipeline/
│   ├── ingest.py
│   ├── agents.py
│   ├── citations.py
│   ├── rumours.py
│   └── portfolio.py
├── data/
├── outputs/
├── test_citations.py
├── test_ingest.py
├── README.md
└── .gitignore
```

## Technology Stack

- Python
- JSON
- Dataclasses
- FastAPI (planned)
- Streamlit (planned)

## AI Model

No external AI/LLM model has been integrated into the current prototype. The existing citation verification and rumour detection components use deterministic Python logic.

## AI Development Disclosure

AI coding assistant used: ChatGPT (OpenAI), for coding guidance, debugging, explanations and development assistance.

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
python -m pip install fastapi uvicorn streamlit pydantic python-dotenv
```

Run the current tests:

```bash
python test_citations.py
python test_ingest.py
```

## Risk Disclaimer

Desk-Check is an educational and experimental project. It is not a registered investment adviser and does not provide financial advice or recommendations to buy, sell or hold securities.

Financial markets involve risk. Forecasts and research outputs are estimates, not guarantees of returns. Always conduct independent research before making investment decisions.

## Project Status

This project is under active development for the Promptwaves / Hack2Skill challenge.

Features and evaluation metrics will be expanded as development progresses.