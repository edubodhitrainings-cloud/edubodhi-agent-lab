"""Milestone 4 checks: the full support flow, still with scripted model replies."""
from agent.agent import run_agent, SYSTEM_PROMPT
from agent.llm import ScriptedLLM


def test_support_flow_ticket_then_docs():
    llm = ScriptedLLM([
        '{"tool": "get_ticket", "args": {"ticket_id": "T-1001"}}',
        '{"tool": "search_docs", "args": {"query": "reset password link expires"}}',
        '{"final": "The reset link expires after 15 minutes, and the user clicked it the next morning. Ask them to request a new link and use it straight away."}',
    ])
    r = run_agent("Why can't the user in T-1001 reset their password?", llm)
    assert [c["tool"] for c in r["tool_calls"]] == ["get_ticket", "search_docs"]
    assert "15 minutes" in r["tool_calls"][1]["result"]
    assert "15 minutes" in r["answer"]


def test_system_prompt_lists_every_tool():
    for name in ("calculator", "search_docs", "get_ticket"):
        assert name in SYSTEM_PROMPT
