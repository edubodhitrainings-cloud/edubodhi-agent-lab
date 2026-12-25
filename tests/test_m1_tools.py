"""Milestone 1 checks: tools."""
import json
from agent.tools import calculator, search_docs, get_ticket


def test_calculator_basic():
    assert calculator("2 + 2") == "4"
    assert calculator("12 * (3 + 4)") == "84"
    assert calculator("7 / 2") == "3.5"
    assert calculator("2 ** 10") == "1024"


def test_calculator_percent_style():
    assert calculator("2450 * 18 / 100") == "441"


def test_calculator_rejects_unsafe_input():
    for bad in ["__import__('os').system('ls')", "open('x')", "abc + 1", "2 +"]:
        assert calculator(bad).startswith("Error:"), bad


def test_calculator_division_by_zero():
    assert calculator("1 / 0").startswith("Error:")


def test_search_docs_finds_best_article():
    out = search_docs("reset password link expired")
    assert out.startswith("[reset-password.md]")
    assert "15 minutes" in out


def test_search_docs_max_results():
    out = search_docs("printer queue toner", max_results=1)
    assert out.count("[") == 1 and "printer-help.md" in out


def test_search_docs_no_match():
    assert search_docs("zebra galaxy") == "No matching articles."


def test_get_ticket_found_and_normalised():
    t = json.loads(get_ticket(" t-1002 "))
    assert t["id"] == "T-1002" and "VPN" in t["subject"]


def test_get_ticket_missing():
    assert get_ticket("T-9999").startswith("Error:")
