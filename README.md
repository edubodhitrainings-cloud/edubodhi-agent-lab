# EDUBODHI AI Agent Lab

Build a real AI agent, step by step, in your browser: an IT support agent that reads tickets, searches help articles, does maths and answers in plain English. Every time you push your code, automatic checks tell you which milestones pass.

Part of [EDUBODHI AI Academy](https://edubodhi.com/agent-lab/). Free to use with your own GitHub account.

## Start in 3 minutes

1. **Copy this lab to your account.** Click the green **Use this template** button, then **Create a new repository**. Make it public if you want to show it in your portfolio.
2. **Open it in Codespaces.** In *your* new repository click **Code → Codespaces → Create codespace on main**. A coding environment opens in your browser with Python ready. Codespaces uses the free monthly allowance of your own GitHub account; stop the codespace when you finish (GitHub stops idle ones automatically).
3. **Run the checks.** In the terminal type `pytest -q`. Everything fails at first: that's your to-do list.

You do **not** need an AI key for Milestones 1–3. The checks use scripted model replies.

## The milestones

| Milestone | File | What you build | Check |
|---|---|---|---|
| 1 · Tools | `agent/tools.py` | A safe calculator, a help-article search and a ticket lookup | `pytest -q tests/test_m1_tools.py` |
| 2 · Agent loop | `agent/agent.py` | Parse the model's JSON reply, run tools safely, loop until a final answer | `pytest -q tests/test_m2_agent.py` |
| 3 · Memory | `agent/agent.py` | Keep the conversation inside a size budget | `pytest -q tests/test_m3_memory.py` |
| 4 · Capstone | whole project | The full support flow, then real-model evals | `pytest -q tests/test_m4_capstone.py` + `python -m evals.run_evals` |

Push after each milestone (`git add . && git commit -m "Milestone 1" && git push`) and watch the **Actions** tab turn green.

## Use a real AI model (Milestone 4)

1. Create a free Gemini API key at [Google AI Studio](https://aistudio.google.com/apikey). You don't need a card for the free tier, but it has low per-minute limits.
2. Save it as a Codespaces secret: GitHub **Settings → Codespaces → Secrets → New secret**, name `GEMINI_API_KEY`, and allow this repository. Restart the codespace.
3. Try it: `python chat.py "Why can't the user in ticket T-1001 reset their password?"`
4. Measure it: `python -m evals.run_evals` (aim for 4/5 or better).

Never paste your key into a file or commit it. If you ever do, delete the key in Google AI Studio and create a new one.

## Get verified

Follow [SUBMIT.md](SUBMIT.md) to earn the **EDUBODHI Certified AI Agent Builder** badge.

## Rules

Please read [ACCEPTABLE_USE.md](ACCEPTABLE_USE.md). This lab is for learning and legitimate projects only.

## Need help?

Courses and live classes: [edubodhi.com](https://edubodhi.com) · Questions: aiacademy@edubodhi.com
