import os
import time

from tools.adb import take_screenshot
from tools.vision import analyze_screen
from agents.planner import plan_next_action
from agents.executor import execute


def run_once(goal: str):
    print("\n==============================")
    print("GOAL:", goal)
    print("==============================")

    # 1) Screenshot
    screenshot_path = take_screenshot()
    print("Screenshot:", screenshot_path)

    # 2) Vision
    screen_desc = analyze_screen(screenshot_path)
    print("\n--- VISION OUTPUT ---")
    print(screen_desc)

    # 3) Planner
    action = plan_next_action(screen_desc, goal)
    print("\n--- PLANNER NEXT ACTION ---")
    print(action)

    # 4) Executor
    print("\n--- EXECUTOR ---")
    execute(action)

    return action


if __name__ == "__main__":
    # Demo goal (we already calibrated YouTube tap)
    goal = "Open YouTube"
    run_once(goal)

    # Optional: wait and take another screenshot after action
    time.sleep(3)
    take_screenshot()
    print("\n✅ Done. Check screenshots/ for before/after images.")
