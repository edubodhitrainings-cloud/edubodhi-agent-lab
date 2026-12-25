"""Talk to your agent with a real AI model (needs your own free GEMINI_API_KEY).

    python chat.py "Why can't the user in ticket T-1001 reset their password?"
"""
import sys
from agent.agent import run_agent
from agent.llm import GeminiLLM

if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or input("Ask the support agent: ")
    result = run_agent(question, GeminiLLM())
    for call in result["tool_calls"]:
        print(f"  [tool] {call['tool']}({call['args']}) -> {call['result'][:80]}")
    print("\nAnswer:", result["answer"])
    print(f"({result['steps']} model calls)")
