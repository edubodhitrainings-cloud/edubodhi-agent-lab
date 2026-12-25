"""Milestone 2 checks: parsing, safe tool calls and the agent loop (no API key needed)."""
from agent.agent import parse_action, run_tool, run_agent
from agent.llm import ScriptedLLM


def test_parse_tool_call():
    assert parse_action('{"tool": "calculator", "args": {"expression": "1+1"}}') == {"tool": "calculator", "args": {"expression": "1+1"}}


def test_parse_final_in_code_fence():
    text = 'Sure!\n```json\n{"final": "All done"}\n```'
    assert parse_action(text) == {"final": "All done"}


def test_parse_missing_args_defaults():
    assert parse_action('{"tool": "get_ticket"}') == {"tool": "get_ticket", "args": {}}


def test_parse_garbage_returns_error():
    assert "error" in parse_action("I think the answer is 4")
    assert "error" in parse_action('{"something": 1}')


def test_run_tool_unknown_and_bad_args():
    assert run_tool("delete_everything", {}).startswith("Error:")
    assert run_tool("calculator", {"wrong": "x"}).startswith("Error:")


def test_agent_uses_tool_then_answers():
    llm = ScriptedLLM(['{"tool": "calculator", "args": {"expression": "2450*18/100"}}', '{"final": "18% of 2450 is 441."}'])
    r = run_agent("What is 18% of 2450?", llm)
    assert r["answer"] == "18% of 2450 is 441."
    assert r["steps"] == 2
    assert r["tool_calls"][0]["result"] == "441"
    # the tool result was shown to the model on the second call
    assert any("Observation: 441" in m["content"] for m in llm.calls[1])


def test_agent_recovers_from_bad_reply():
    llm = ScriptedLLM(["not json at all", '{"final": "ok"}'])
    r = run_agent("hi", llm)
    assert r["answer"] == "ok" and r["steps"] == 2
    assert any(m["content"].startswith("Error:") for m in llm.calls[1] if m["role"] == "user")


def test_agent_stops_at_max_steps():
    llm = ScriptedLLM(['{"tool": "calculator", "args": {"expression": "1+1"}}'] * 10)
    r = run_agent("loop forever", llm, max_steps=3)
    assert r["steps"] == 3
    assert r["answer"].startswith("Sorry")


def test_agent_survives_tool_errors():
    llm = ScriptedLLM(['{"tool": "get_ticket", "args": {"ticket_id": "T-404"}}', '{"final": "That ticket does not exist."}'])
    r = run_agent("Look at T-404", llm)
    assert r["tool_calls"][0]["result"].startswith("Error:")
    assert r["answer"] == "That ticket does not exist."
