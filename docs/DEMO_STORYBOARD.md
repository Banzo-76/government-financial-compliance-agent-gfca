# Demo Storyboard

## Purpose

This document defines the demonstration storyline for GFCA. The demo must show that GFCA is a governed prototype of the **Treasury Compliance Intelligence Platform**, rather than a generic chatbot.

## Core Demo Message

GFCA helps Treasury officials move from raw expenditure data to actionable oversight intelligence.

```text
Dataset
↓
Risk Analysis
↓
Treasury Observations
↓
Recommendations
↓
Executive Markdown Report
```

## Demo Scenario

A Provincial Treasury analyst receives a 12-record synthetic expenditure dataset for review. The dataset contains the exact input fields `Department`, `Programme`, `Item`, `Current_Budget`, `Expenditure` and `Quarter`. The analyst uses GFCA to review the dataset and produce a Treasury oversight output.

The current deterministic pipeline identifies High and Critical expenditure areas, generates Treasury-style observations, drafts management recommendations and produces an executive Markdown report.

## Demo Flow

### Step 1: Introduce the Problem

Public-sector financial oversight depends on the ability to convert expenditure data into meaningful insights quickly and consistently. Manual review and report preparation consume specialist time and can delay the identification of emerging risks.

### Step 2: Show the Dataset

Show the 12 synthetic records and the exact field names documented in `data/DATA_DICTIONARY.md`.

### Step 3: Run the Current Prototype

From the root of `submission_package/`, run:

```bash
python source/run_agent.py data/sample_government_expenditure.csv
```

Explain that the deterministic Python pipeline is operational. The **GFCA Treasury Orchestrator Agent** currently provides the Google ADK entry point and project-status tool. Connecting the Agent to the full analytical toolset is a **[Future Roadmap]** enhancement.

### Step 4: Display Risk Results

Show records processed, High or Critical findings, the risk summary and the departmental risk profile.

### Step 5: Display Treasury Observations

Show the rules-based Treasury observations that convert verified analytical findings into oversight language.

### Step 6: Display Recommendations

Show practical recommendations designed to support management action without replacing professional judgement.

### Step 7: Show the Current Report Output

Show the generated Markdown report and the validated copy in `results/gfca_treasury_report.md`. Microsoft Word export and government-template integration are **[Future Roadmap]** capabilities.

## Success Criteria

The demo is successful if judges understand that GFCA solves a real business problem, keeps calculations deterministic, produces reproducible business value from the 12-record prototype and provides a governed foundation for future agentic orchestration.

## Recommended Demo Length

The ideal demo should be 3 to 5 minutes. Do not over-explain the code. Focus on the business journey: raw data becomes oversight intelligence.

## Closing Demo Message

GFCA demonstrates a current, auditable prototype and a credible future path for stronger compliance monitoring, more consistent reporting and improved executive decision support.
