"""Milestone 2: the agent loop.  Milestone 3: memory.

How this agent works (the "ReAct" pattern):
1. We send the model the question, the list of tools and the conversation so far.
2. The model replies with ONE JSON object: either a tool call
       {"tool": "search_docs", "args": {"query": "reset password"}}
   or a final answer
       {"final": "Here is how to reset your password..."}
3. If it is a tool call, we run the tool and add the result to the conversation as an observation.
4. Repeat until the model gives a final answer or we reach max_steps.

Replace every `raise NotImplementedError`, then run:  pytest tests/test_m2_agent.py tests/test_m3_memory.py
"""
import json
import re

from agent.tools import TOOLS, TOOL_DESCRIPTIONS

SYSTEM_PROMPT = f"""You are a helpful IT support agent for a small company.
Use the tools to look things up instead of guessing. Reply with ONE JSON object and nothing else.
To call a tool: {{"tool": "<name>", "args": {{...}}}}
To answer:      {{"final": "<your answer for the user>"}}

Tools:
{TOOL_DESCRIPTIONS}
"""


def parse_action(text: str) -> dict:
    """Turn the model's reply into a dict.

    Rules:
    - Models sometimes wrap JSON in ```json fences or add words around it: find the first {...} block.
    - Return {"tool": name, "args": dict} for a tool call (args defaults to {} if missing).
    - Return {"final": answer} for a final answer.
    - If there is no valid JSON, or it has neither "tool" nor "final", return
      {"error": "<short explanation>"}  (do NOT raise an exception).
    """
    raise NotImplementedError("Milestone 2: write parse_action()")


def run_tool(name: str, args: dict) -> str:
    """Run one tool safely and always return a string.

    Rules:
    - Unknown tool name -> "Error: unknown tool <name>"
    - Wrong arguments or any exception inside the tool -> a string starting with "Error:"
      (the agent must keep going, not crash).
    """
    raise NotImplementedError("Milestone 2: write run_tool()")


def trim_history(messages: list, max_chars: int = 6000) -> list:
    """Milestone 3: keep the conversation inside a size budget.

    messages is a list of {"role": ..., "content": ...} dicts. The first message is the system prompt.
    Rules:
    - Always keep the first message (system prompt) and the last message.
    - Drop the OLDEST messages in between until the total length of all "content" strings
      is <= max_chars (or only the first and last remain).
    - Return a new list; do not change the list you were given.
    """
    raise NotImplementedError("Milestone 3: write trim_history()")


def run_agent(question: str, llm, max_steps: int = 6) -> dict:
    """Answer a question using the model and the tools.

    llm is any object with a method  llm.chat(messages) -> str  (see agent/llm.py).
    Return a dict:
        {"answer": <final answer text or a polite fallback>,
         "steps": <number of model calls made>,
         "tool_calls": [ {"tool": name, "args": args, "result": result}, ... ]}
    Rules:
    - Start messages with {"role": "system", "content": SYSTEM_PROMPT} and {"role": "user", "content": question}.
    - Each step: call llm.chat(trim_history(messages)), parse the reply with parse_action.
      * final  -> stop and return it.
      * tool   -> run_tool, record it in tool_calls, add the model reply as an "assistant" message and
                  "Observation: <result>" as a "user" message, then continue.
      * error  -> add "Error: <explanation>. Reply with one JSON object." as a "user" message and continue.
    - If max_steps is reached without a final answer, return the answer
      "Sorry, I couldn't finish that. Please try rephrasing your question."
    """
    raise NotImplementedError("Milestone 2: write run_agent()")
