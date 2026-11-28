# Multi-Agent System with CrewAI

## Project Description
An internship project that combines a three-agent CrewAI workflow for market research with a supervised-learning pipeline for market-demand classification.

## Problem Statement
Build a reproducible system that turns a market topic and sample dataset into a structured report while demonstrating ML preprocessing and model evaluation.

## Objectives
- Collaborate through researcher, analyst, and writer agents.
- Classify synthetic market-demand categories.
- Generate reports in mock and real CrewAI modes.
- Expose market research through FastAPI.

## Technologies Used
Python 3.12, CrewAI, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, Jupyter, Joblib, FastAPI, Uvicorn, python-dotenv.

## Project Architecture
`main.py` -> `crew.py` -> researcher, analyst, writer -> sequential tasks -> Markdown report.

## Agent Descriptions
- **Researcher:** gathers findings and identifies competitors/trends.
- **Analyst:** compares findings and identifies opportunities/threats.
- **Writer:** produces the professional report.

## Folder Structure
See the required project folders in `agents/`, `tasks/`, `tools/`, `preprocessing/`, `data/`, `notebooks/`, `models/`, `results/`, and `docs/`.

## Installation
```powershell
py -3.12 -m venv venv
venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## API Configuration
Copy `.env.example` to `.env`. `CREWAI_MOCK_MODE=true` uses deterministic local data. Set it to `false` and provide `OPENAI_API_KEY` for real LLM execution. `SERPER_API_KEY` enables future web search integration.

## Dataset Description
`data/sample_dataset.csv` contains 30 clearly labeled synthetic records for a market-demand category target. It is not real market evidence.

## Machine Learning Methodology
The model predicts a meaningful `market_demand` category (Low, Medium, or High) from synthetic market features. Target leakage is avoided by excluding the target and synthetic marker. Pipelines and held-out/fold-aware preprocessing will be used.

## Run the Application
```powershell
python main.py
uvicorn app:app --reload
```

## Sample Input
`Analyse the electric vehicle market in India`

## Testing Results
Testing evidence must be added only after commands are run. See `docs/test_summary.md`.

## Screenshots
Screenshots are not fabricated. Add terminal evidence after successful execution.

## Limitations
The dataset is synthetic and small. Mock reports are not live market research.

## Future Improvements
See `docs/enhancement_plan.md`.
