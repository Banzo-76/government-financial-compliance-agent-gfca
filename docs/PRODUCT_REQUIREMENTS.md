# Product Requirements Document

## Product Name

Government Financial Compliance Agent (GFCA), a prototype of the **Treasury Compliance Intelligence Platform**

## Product Vision

To provide a responsible AI-powered Treasury oversight capability that transforms expenditure data into risk intelligence, recommendations and executive reporting.

## Target Users

- Treasury analysts
- Chief Financial Officers
- Accounting officers
- Internal audit units
- Executive management
- Oversight committees

## User Needs

Users need faster ways to identify financial risks, explain expenditure pressures, generate consistent Treasury observations and prepare reliable executive reports.

## Current Prototype Functional Requirements

1. Load expenditure data from CSV.
2. Validate required fields.
3. Calculate utilisation percentage.
4. Assign risk levels.
5. Summarise risk by level, department and programme.
6. Generate Treasury observations.
7. Generate recommendations.
8. Build an executive Markdown report.
9. Save the report for review.
10. Provide a Google ADK-compatible Agent entry point and project-status tool.

## Non-Functional Requirements

- Deterministic calculations.
- Transparent risk thresholds.
- Repeatable outputs.
- Portable local execution.
- Clear separation between calculation and narrative.
- No dependence on confidential government data.

## Current Prototype Success Metrics

- The 12-record dataset is processed successfully.
- A risk profile is generated.
- High and Critical findings are identified.
- An executive Markdown report is produced.
- The Agent can explain project status and governance principles.
- The submission package is complete.

## [Future Roadmap] Planned Enhancements

- Connect the Agent to the risk, observation, recommendation and reporting tools.
- Add multi-year trend analysis and approved live-system integration.
- Add dashboards, anomaly detection, audit evidence packs and governed enterprise deployment.
- Add Microsoft Word export using approved templates.

## Out of Scope for the Current Prototype

- Direct BAS or Vulindlela integration.
- Live government system connection.
- Real confidential data processing.
- Automated approval decisions.
- Replacement of professional judgement.
