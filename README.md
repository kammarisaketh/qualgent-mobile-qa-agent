# QualGent Mobile QA Multi-Agent System

A multi-agent system that acts like a mobile QA team on an Android emulator.

## Agents

- Vision: reads screenshots (Gemini multimodal)
- Planner: decides next action from goal + screen
- Executor: runs ADB actions (tap/swipe/type)
- Supervisor: verifies goal completion (PASS/FAIL)

## How to run

1. Start Android Emulator (Pixel 6, Android 14 / API 34)
2. Create `.env`:
   ADB_DEVICE=emulator-5554
   GEMINI_API_KEY=YOUR_KEY
3. Install:
   pip install -r requirements.txt
4. Run:
   python main.py

## Outputs

- screenshots/ (step evidence)
- run*logs/results*\*.json (structured run report)
- report.md (framework memo)
