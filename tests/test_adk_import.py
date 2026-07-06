from agent.treasury_capstone_agent.agent import root_agent


def test_root_agent_exists():
    assert root_agent is not None
    assert root_agent.name == "treasury_capstone_orchestrator"
