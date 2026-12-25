"""Milestone 4: measure your agent with a real model (needs GEMINI_API_KEY).

    python -m evals.run_evals

Prints a score for each question: did the agent use the right tool, and does the answer mention the key fact?
Free-tier keys have low per-minute limits, so this waits a few seconds between questions.
"""
import json, time
from pathlib import Path
from agent.agent import run_agent
from agent.llm import GeminiLLM

cases = json.loads((Path(__file__).parent / "eval_cases.json").read_text())
llm = GeminiLLM(); passed = 0
for i, c in enumerate(cases, 1):
    r = run_agent(c["question"], llm)
    used = any(t["tool"] == c["must_use_tool"] for t in r["tool_calls"])
    mentions = all(k.lower() in r["answer"].lower() for k in c["answer_should_mention"])
    ok = used and mentions; passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {c['question']}\n      tool used: {used} · key fact: {mentions}\n      answer: {r['answer'][:150]}")
    time.sleep(13)
print(f"\nScore: {passed}/{len(cases)}  (aim for at least 4/5, then record your demo)")
