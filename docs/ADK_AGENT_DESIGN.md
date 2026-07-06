# ADK Agent Design

## Purpose

This document describes how GFCA uses Google ADK as the orchestration layer for the **Treasury Compliance Intelligence Platform**.

## Root Agent

The root agent is the **GFCA Treasury Orchestrator Agent**. The Agent explains the project, coordinates approved tools and provides a controlled interface for interacting with the Treasury workflow.

## Current Prototype Tool

The implemented tool is `get_project_status`. It returns the current status of the prototype, including the protected Version 1.0 engine, Capstone workspace, supported input and submission track.

The current 12-record prototype includes the ADK entry point and the deterministic analytical pipeline, but the Agent is not yet connected to the full set of analytical functions.

## [Future Roadmap] Planned Tools

- `calculate_risk_profile(dataset_path)`
- `generate_treasury_observations(dataset_path)`
- `generate_recommendations(dataset_path)`
- `build_executive_report(dataset_path)`

These tools are planned enhancements and are not implemented in the current prototype.

## Agent Instructions

The Agent is instructed to avoid inventing financial figures. It must rely on deterministic tools for calculations and remain explicit about limitations.

## Design Rationale

The ADK layer provides the agentic interface. The Python modules provide the controlled analytical engine. This combination supports both innovation and governance.

The governing design principle is that deterministic financial calculations are performed by Python engines, while the AI agent interprets verified results to produce Treasury oversight intelligence.

## [Future Roadmap] Multi-Agent Design

The platform may later be expanded into specialised sub-agents:

- Risk Analysis Agent
- Treasury Observation Agent
- Recommendation Agent
- Executive Reporting Agent
- Governance Review Agent

The current prototype uses a single orchestrator entry point to keep the competition submission focused and reliable.
