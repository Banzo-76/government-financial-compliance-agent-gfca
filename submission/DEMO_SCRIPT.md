# Demo Script

## Opening: The Business Problem

Public-sector financial oversight relies heavily on manual processes. Analysts, Treasury officials, internal auditors and executive management teams routinely spend significant time reviewing expenditure information, assessing budget utilisation, identifying compliance risks, drafting Treasury observations, formulating recommendations and compiling executive reports.

These processes are repetitive, time-sensitive and highly dependent on specialist financial knowledge. The challenge is not a lack of data. The challenge is turning expenditure data into timely, actionable oversight intelligence.

## Introduce GFCA

This is the Government Financial Compliance Agent, or GFCA. It is a governed prototype of the **Treasury Compliance Intelligence Platform**, developed for the Agents for Business track.

The current prototype uses a 12-record synthetic expenditure dataset to demonstrate a reproducible journey from raw data to risk classifications, Treasury observations, management recommendations and an executive Markdown report.

## Show the Dataset

Here is the synthetic government expenditure dataset. Its exact input fields are `Department`, `Programme`, `Item`, `Current_Budget`, `Expenditure` and `Quarter`, matching `data/DATA_DICTIONARY.md` and the source code.

## Run the Current Prototype

From the root of the package, I run:

```bash
python source/run_agent.py data/sample_government_expenditure.csv
```

The system loads the data, validates required fields, calculates `Utilisation_Percentage`, assigns `Risk_Level` and builds the reporting outputs.

## Explain How the System Works

Deterministic financial calculations are performed by Python engines, while the AI agent interprets verified results to produce Treasury oversight intelligence.

In this current submission, the deterministic Python pipeline is operational. The **GFCA Treasury Orchestrator Agent** provides the Google ADK entry point and a controlled project-status tool. Connecting the Agent directly to the analytical tools is a **[Future Roadmap]** enhancement.

## Explain Risk Results

The current run processes all 12 records and identifies Low, Medium, High and Critical risk areas through fixed, transparent thresholds. It does not use invented AI reasoning for calculations.

## Explain Treasury Observations

The Treasury Observation Engine converts verified High and Critical findings into Treasury-style oversight observations. This turns numerical results into clear oversight language.

## Explain Recommendations

The Recommendation Engine generates practical actions for management attention. These recommendations support decision-making but do not replace professional judgement.

## Show the Current Report Output

Finally, the system generates an executive Markdown report. The validated output is available at `results/gfca_treasury_report.md` and can support review by senior management and oversight structures.

Microsoft Word export, live dashboards, multi-year analysis, live-system integration and full Agent tool orchestration are **[Future Roadmap]** capabilities. They are not part of the current prototype demonstration.

## Closing

GFCA demonstrates a responsible approach to AI in financial governance. The calculations remain deterministic and auditable. The platform provides a practical current prototype and a governed path towards more advanced Treasury oversight intelligence.
