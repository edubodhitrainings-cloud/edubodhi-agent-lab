"""Milestone 1: the tools your agent can use.

Each tool is a plain Python function that takes simple arguments and returns a string.
The agent (Milestone 2) decides which tool to call; the tool does the real work.

Replace every `raise NotImplementedError` with your own code, then run:  pytest tests/test_m1_tools.py
"""
import ast
import json
import operator
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
TICKETS_FILE = ROOT / "data" / "tickets.json"

# Operators the calculator is allowed to use. Never use eval() on text from a model or a user.
_ALLOWED = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
    ast.Pow: operator.pow, ast.Mod: operator.mod, ast.USub: operator.neg, ast.UAdd: operator.pos,
}


def calculator(expression: str) -> str:
    """Safely evaluate a maths expression such as "12 * (3 + 4)" and return the result as text.

    Rules:
    - Support + - * / ** % and brackets, with whole numbers and decimals.
    - Return whole-number results without ".0" (so "2 + 2" gives "4", "7 / 2" gives "3.5").
    - Anything else (names, function calls, letters) must return a string that starts with "Error:".
    - Division by zero must return a string that starts with "Error:".
    Hint: parse with ast.parse(expression, mode="eval") and walk the tree using _ALLOWED.
    """
    raise NotImplementedError("Milestone 1: write calculator()")


def search_docs(query: str, max_results: int = 2) -> str:
    """Search the help articles in docs/*.md and return the best matches as text.

    Rules:
    - Score each file by how many words of the query (lower-case, 3+ letters) appear in it.
    - Return up to max_results files with a score above zero, best first, formatted as:
        "[file-name.md]\n<the file's text>"   joined by "\n\n"
    - If nothing matches, return exactly "No matching articles."
    """
    raise NotImplementedError("Milestone 1: write search_docs()")


def get_ticket(ticket_id: str) -> str:
    """Look up a support ticket in data/tickets.json by its id (for example "T-1001").

    Rules:
    - Accept ids in any letter case and with spaces around them ("t-1001 " works).
    - Return the ticket as a JSON string (json.dumps) if found.
    - If not found, return a string that starts with "Error:".
    """
    raise NotImplementedError("Milestone 1: write get_ticket()")


TOOLS = {
    "calculator": calculator,
    "search_docs": search_docs,
    "get_ticket": get_ticket,
}

TOOL_DESCRIPTIONS = """calculator(expression): do maths, e.g. {"tool": "calculator", "args": {"expression": "12*4"}}
search_docs(query): search the help articles, e.g. {"tool": "search_docs", "args": {"query": "reset password"}}
get_ticket(ticket_id): read a support ticket, e.g. {"tool": "get_ticket", "args": {"ticket_id": "T-1001"}}"""
