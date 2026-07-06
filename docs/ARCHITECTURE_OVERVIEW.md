# Architecture Overview

## Architecture Principle

GFCA separates deterministic financial computation from AI-assisted interpretation. This allows the **Treasury Compliance Intelligence Platform** to benefit from AI while preserving financial control and auditability.

Deterministic financial calculations are performed by Python engines, while the AI agent interprets verified results to produce Treasury oversight intelligence.

In the current 12-record prototype, the deterministic pipeline is operational. Full tool-mediated orchestration by the Agent is a planned enhancement.

## Current Prototype Logical Architecture

```text
Input Dataset
    ↓
Data Loader
    ↓
Data Validator
    ↓
Risk Scoring Engine
    ↓
Department and Programme Profilers
    ↓
Treasury Observation Engine
    ↓
Recommendation Engine
    ↓
Report Formatter
    ↓
Markdown Report
```

## Current Agent Architecture

```text
GFCA Treasury Orchestrator Agent
    └── Project Status Tool
```

The Agent currently provides a governed ADK entry point and project-status response.

## Current Component Responsibilities

### Data Loader

Loads CSV expenditure data and prepares it for processing.

### Data Validator

Confirms that required fields are present and contain usable values.

### Risk Scoring Engine

Calculates budget utilisation and assigns risk levels.

### Treasury Observation Engine

Converts verified analytical findings into Treasury-style oversight observations.

### Recommendation Engine

Generates practical management recommendations from verified risk findings.

### Report Formatter

Produces the executive Markdown reporting output.

## Governance Design

All numerical outputs originate from deterministic Python tools. Narrative outputs are derived from verified tool outputs. The system does not create financial figures through language generation.

## [Future Roadmap] Planned Architecture Enhancements

```text
GFCA Treasury Orchestrator Agent
    ├── Risk Profile Tool
    ├── Observation Tool
    ├── Recommendation Tool
    └── Reporting Tool
```

Planned enhancements include Microsoft Word export, report packaging, multi-year trend analysis, dashboards, anomaly detection, audit-trail management and governed integration with approved government financial data sources. These capabilities are not implemented in the current prototype.
