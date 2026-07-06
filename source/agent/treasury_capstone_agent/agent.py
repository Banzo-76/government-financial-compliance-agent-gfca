from google.adk.agents import Agent


def get_project_status() -> dict:
    """Return the current status of the Government Financial Compliance Agent."""
    return {
        "project": "Government Financial Compliance Agent",
        "version_1_engine": "Operational and protected",
        "capstone_workspace": "Operational",
        "current_stage": "Submission engineering and ADK tool integration",
        "supported_input": "Synthetic CSV expenditure data",
        "submission_track": "Agents for Business",
        "governance_principle": "Deterministic calculations, AI-assisted interpretation",
    }


root_agent = Agent(
    name="treasury_capstone_orchestrator",
    model="gemini-3.5-flash",
    description="Treasury orchestration agent for government financial compliance analysis.",
    instruction=(
        "You are the Treasury Orchestrator for the Government Financial Compliance Agent. "
        "Coordinate safe, evidence-based analysis of synthetic government expenditure data. "
        "Do not invent financial figures. Calculations must come from approved deterministic tools. "
        "Explain findings in professional Treasury language and remain explicit about limitations."
    ),
    tools=[get_project_status],
)
