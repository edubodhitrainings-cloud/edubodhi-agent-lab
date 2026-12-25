"""Milestone 3 checks: conversation memory budget."""
from agent.agent import trim_history


def _msgs(n, size=100):
    return [{"role": "system", "content": "S" * 50}] + [{"role": "user", "content": str(i) * size} for i in range(n)]


def test_keeps_everything_when_small():
    m = _msgs(3, 10)
    assert trim_history(m, 6000) == m


def test_drops_oldest_middle_messages():
    m = _msgs(10, 100)
    out = trim_history(m, 450)
    assert out[0] == m[0] and out[-1] == m[-1]
    assert sum(len(x["content"]) for x in out) <= 450
    assert out[1:] == m[-(len(out) - 1):]  # the newest messages are the ones kept


def test_does_not_modify_input():
    m = _msgs(10, 100); copy = [dict(x) for x in m]
    trim_history(m, 300)
    assert m == copy


def test_minimum_is_first_and_last():
    m = _msgs(5, 1000)
    out = trim_history(m, 10)
    assert out == [m[0], m[-1]]
