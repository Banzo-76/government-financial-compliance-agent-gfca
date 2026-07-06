# Government Financial Compliance Agent (GFCA)

## Project overview

Public-sector financial oversight relies heavily on manual processes. Analysts, Treasury officials, internal auditors and executive management teams routinely spend significant time reviewing expenditure information, assessing budget utilisation, identifying compliance risks, drafting Treasury observations, formulating recommendations and compiling executive reports.

The challenge is not a lack of data. The challenge is transforming data into actionable oversight intelligence.

Government Financial Compliance Agent (GFCA) is a governed prototype of the **Treasury Compliance Intelligence Platform**. The current submission processes a 12-record synthetic expenditure dataset through a reproducible Python pipeline that produces deterministic risk classifications, Treasury-style observations, management recommendations and an executive Markdown report.

Deterministic financial calculations are performed by Python engines, while the AI agent interprets verified results to produce Treasury oversight intelligence.

The current deterministic pipeline is operational. The **GFCA Treasury Orchestrator Agent**, implemented through Google ADK, currently exposes a controlled project-status tool. Full tool-mediated integration between the Agent and the analytical engines is a **[Future Roadmap]** enhancement.

## Problem and evaluation approach

This capstone is an open-ended, judge-reviewed project rather than a conventional tabular Kaggle leaderboard competition. There is therefore no single numerical leaderboard metric or required `submission.csv`. Evaluation is based on the quality, usefulness, technical implementation, reproducibility, governance and communication of the project. The supplied prototype is validated through automated tests and reproducible sample outputs.

## Implemented prototype

- CSV loading and required-column validation.
- Deterministic budget-utilisation calculations.
- Low, Medium, High and Critical risk classification.
- Department and programme profiles.
- Rules-based Treasury-style observations and management recommendations.
- Markdown report generation.
- Google ADK entry point for the GFCA Treasury Orchestrator Agent, with the current `get_project_status` tool.
- Automated unit and import tests.

## Directory structure

```text
submission_package/
├── README.md
├── requirements.txt
├── pytest.ini
├── source/             # Executable Python modules and ADK agent
├── tests/              # Automated validation tests
├── data/               # Synthetic sample data, generator and dictionary
├── docs/               # Project, requirements, architecture and demo documentation
├── diagrams/           # Mermaid and D2 architecture source files
├── presentation/       # Competition presentation
├── submission/         # Kaggle write-up and demonstration script
└── results/            # Generated report, validation evidence and audit logs
```

## Installation

Python 3.11 or later is recommended.

```bash
python -m venv .venv
```

Activate the environment, then install all required dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run the deterministic pipeline

From the root of `submission_package/`:

```bash
python source/run_agent.py data/sample_government_expenditure.csv
```

The code writes the generated report to:

```text
outputs/gfca_treasury_report.md
```

A validated copy is already included at [results/gfca_treasury_report.md](results/gfca_treasury_report.md).

## Run the tests

```bash
pytest -q
```

The tests verify the risk-scoring logic and the ADK agent import.

## ADK agent

The ADK entry point is:

```text
source/agent/treasury_capstone_agent/agent.py
```

It uses the Gemini model family through Google ADK. Interactive model calls require valid Google authentication, but the deterministic pipeline and supplied tests do not require an API key.

## Presentation and key results

- [Competition presentation](presentation/GFCA_Competition_Presentation.pptx)
- [Generated Treasury report](results/gfca_treasury_report.md)
- [Validation report](results/VALIDATION_REPORT.md)
- [Editorial changelog](results/CHANGELOG.md)
- [Distribution manifest](results/DISTRIBUTION_MANIFEST.md)
- [Complete removal log](results/REMOVAL_LOG.md)

The bundled 12-record synthetic dataset produces five High or Critical findings under the supplied deterministic thresholds.

The presentation contains both current-prototype content and strategic future-state content. Projected percentages, live-system integration, multi-agent operation, enterprise data infrastructure and other unimplemented capabilities are visibly labelled as **Projected / Future State** or **Planned Enhancement**. They are not benchmark results from the supplied 12-record prototype. The measured, reproducible results are the generated report and test outcomes in `results/`.

## Dataset and synthetic generation

`data/sample_government_expenditure.csv` contains synthetic government expenditure records and no confidential operational data. Field definitions and risk thresholds are documented in `data/DATA_DICTIONARY.md`.

`data/generate_sample_dataset.py` is the original optional generator. It creates a representative six-record sample in the current working directory. The bundled 12-record CSV is the dataset used for the validated competition run.

## [Future Roadmap]

Planned enhancements include connecting the Agent to the deterministic analysis tools, multi-year trend analysis, approved live-system integration, dashboards, anomaly detection, audit evidence packs and governed enterprise deployment. These capabilities are not implemented in the current 12-record prototype.

## Submission notes

The judge-facing submission text is in [submission/KAGGLE_WRITEUP.md](submission/KAGGLE_WRITEUP.md), and the reproducible demonstration sequence is in [submission/DEMO_SCRIPT.md](submission/DEMO_SCRIPT.md).

A public repository URL and demonstration video URL are external publishing items and are not included because neither was present in the uploaded ZIP.
